"""Finn og les opptakene fra EV3."""
from pathlib import Path

import numpy as np

MAPPE = Path(__file__).resolve().parent
# I nettleseren ligger opptakene i arbeidsmappa. På egen maskin ligger de i mappa opptak.
OPPTAK = (Path.cwd(), MAPPE.parent / "opptak")


def finnes(navn):
    return any((mappe / (navn + ".csv")).is_file() for mappe in OPPTAK)


def filsti(fil):
    if not fil:
        raise ValueError("Fyll inn navnet på opptaket.")
    fil = str(fil) if str(fil).lower().endswith(".csv") else f"{fil}.csv"
    for mappe in OPPTAK:
        if (mappe / fil).is_file():
            return mappe / fil
    andre = sorted({f.stem for mappe in OPPTAK if mappe.is_dir() for f in mappe.glob("*.csv")})
    raise FileNotFoundError(f"Finner ikke opptaket {Path(fil).stem}. "
                            + ("Her ligger " + ", ".join(andre) + "." if andre else "Ingen opptak er lagt inn ennå."))


def ulike_filer(*filer):
    """En ny kopi av et opptak teller ikke som et nytt forsøk."""
    from hashlib import sha256
    sett = set()
    for fil in filer:
        if not fil:
            continue
        innhold = sha256(filsti(fil).read_bytes()).digest()
        if innhold in sett:
            raise ValueError("Bruk forskjellige opptak. To av filene har samme innhold.")
        sett.add(innhold)


def les_opptak(fil):
    """Behold CTMs prøver og tidsordnede markører hver for seg."""
    try:
        from ctm_data import recording
    except ModuleNotFoundError as feil:
        if feil.name != "ctm_data":
            raise
        raise ImportError(
            "Mangler ctm_data.py i mappa verktoy. Last ned prosjektet på nytt."
        ) from feil
    tur = recording(fil)
    data = {navn: tur[navn] for navn in (*tur.channels, *tur.states)}
    data["elapsed_ms"] = tur.elapsed_ms
    data["tid_s"] = tur.time
    hendelser = tur.events
    data["merker"] = [
        (ms, kode, {navn: hendelser[navn][i] for navn in tur.states})
        for i, (ms, kode) in enumerate(zip(hendelser.elapsed_ms, hendelser.code))
    ]
    return data


def hent(kilde, eksempel, fil, *kanaler, stille=False):
    if kilde == "raa":
        sti = MAPPE / "raadata" / ("sim_" + eksempel + ".csv")
        tittel = "SIMULERT OPPTAK"
    elif kilde == "egen":
        sti = filsti(fil)
        tittel = "EGET OPPTAK"
    else:
        raise ValueError('Velg "sim" (tabell), "raa" (simulert opptak) eller "egen".')
    if not stille:
        print(tittel, sti.name)
    try:
        data = les_opptak(sti)
    except ValueError as feil:
        raise ValueError(f"Sjekk originalfila {sti.name}. {feil}") from feil
    for kanal in kanaler:
        if kanal not in data:
            raise ValueError(f"Mangler {kanal} i {sti.name}. Sjekk port, måletype og enhet.")
        if kanal.endswith(("_light_pct", "_ambient_pct")) and not np.all(
                (data[kanal] >= 0) & (data[kanal] <= 100)):
            raise ValueError(f"Sjekk {kanal}. Prosentverdier må ligge mellom 0 og 100.")
    return data


def maal(verdi, navn):
    if verdi is None or not np.isfinite(verdi) or verdi <= 0:
        raise ValueError(f"Fyll inn {navn} med et positivt tall.")
    return verdi


def vinkler(data, fortegn):
    if len(fortegn) != 2 or not np.isin(fortegn, [-1, 1]).all():
        raise ValueError("Bruk 1 eller -1 for hver motor.")
    for port, tegn in zip("BC", fortegn):
        v = data[port + "_deg"]
        endring = tegn * (v - v[0])
        if endring[-1] <= 0:
            raise ValueError(f"Sjekk retning og bevegelse for {port}.")
        data[port + "_grad"] = endring
    return data


def bil(data, omkrets, fortegn=(-1, -1), periode_ms=50, del_s=None, stille=False):
    """Kontroller råtider før vi velger et sammenhengende stykke."""
    data["omkrets_mm"] = maal(omkrets, "målt hjulomkrets i mm")
    vinkler(data, fortegn)
    t, s = data["tid_s"], data["p4_range_mm"]
    dt = np.diff(data["elapsed_ms"])
    grense = 1.75 * maal(periode_ms, "ønsket måleintervall i ms")
    if not len(dt):
        raise ValueError("Ta opp hele turen.")
    if not stille:
        print("Tidssteg i ms (min, median, maks)", min(dt), np.median(dt), max(dt))
        print("Like avstander på rad (antall)", sum(np.diff(s) == 0))
    feil = (s >= 2550) | (s <= 0)
    if feil.any():
        print("Sjekk ekko (bl.a. 2550 mm) ved tid i s", t[feil])
    if (dt > grense).any():
        print("Tidshull etter (s)", t[:-1][dt > grense])
    if not feil[:3].any() and not feil[-3:].any() and np.median(s[-3:]) <= np.median(s[:3]):
        raise ValueError("Avstanden må øke når bilen rygger. Kontroller ekko og hjul.")
    valgt = np.ones(len(t), dtype=bool)
    if del_s is not None:
        start, slutt = del_s
        valgt = (start <= t) & (t <= slutt)
    if valgt.sum() < 3 or feil[valgt].any() or np.any(np.diff(data["elapsed_ms"][valgt]) > grense):
        raise ValueError("Velg en sammenhengende del uten hull eller feil ekko, eller mål på nytt.")
    return dict(tid_s=t[valgt], avstand_mm=s[valgt], omkrets_mm=omkrets,
                B_grad=data["B_grad"][valgt], C_grad=data["C_grad"][valgt])


def avsluttet(d, forventet=1):
    """Avslutningsfelt for lysfølger, skive, ferje og bølgemaskin."""
    status = d.get("v_ferdig")
    if status is None:
        raise ValueError("Mangler v_ferdig. Sjekk opptaksvalget.")
    kjent = status[np.isfinite(status)]
    if (len(status) < 3 or d["elapsed_ms"][0] != 0 or not np.isnan(status[0])
            or not np.all(status[-2:] == forventet)
            or not np.isin(kjent, [0, forventet]).all() or np.any(np.diff(kjent) < 0)
            or any(ms > d["elapsed_ms"][-1] for ms, _, _ in d["merker"])):
        raise ValueError("Ufullstendig forsøk. Kontroller avslutningen og behold originalen.")
    if "v_ready" in d and d["v_ready"][-1] != 0:
        raise ValueError("Mangler avslutning av siste målevindu.")
