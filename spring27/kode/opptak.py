"""Felles inngang for opptak. Prosjekttabeller leses fortsatt av les.py."""
from pathlib import Path

import numpy as np

MAPPE = Path(__file__).resolve().parent


def filsti(fil):
    if not fil:
        raise ValueError("Fyll inn filnavnet fra opptaket.")
    sti = Path(fil).expanduser()
    if not sti.is_absolute():
        sti = (Path.cwd() if MAPPE.name == ".prosjekt" else MAPPE) / sti
    if not sti.is_file():
        raise FileNotFoundError(f"Finner ikke {sti}. Sjekk mappa og filnavnet.")
    return sti


# Enkel sensorleser fra Fra EV3 til graf.
def les_opptak(fil):
    with fil.open(encoding="utf-8-sig") as kilde:
        navn = kilde.readline().strip().split(",")
        if (navn[0] != "elapsed_ms" or not 2 <= len(navn) <= 21 or "" in navn
                or len(set(navn)) != len(navn)):
            raise ValueError("Velg original CSV fra Brick Studio med elapsed_ms først.")
        if "event" in navn or "event_seq" in navn or any(k.startswith("v_") for k in navn):
            raise ValueError("Velg et opptak med bare sensorer og motorer.")
        tall = np.loadtxt(kilde, delimiter=",", comments=None, ndmin=2)
    if tall.size == 0 or tall.shape[1] != len(navn) or not np.isfinite(tall).all():
        raise ValueError("Sjekk om det mangler målinger. Prøv å lagre CSV på nytt.")
    if tall[0, 0] < 0 or np.any(tall[:, 0] % 1) or np.any(np.diff(tall[:, 0]) <= 0):
        raise ValueError("Bruk stigende, hele millisekunder.")
    return dict(zip(navn, tall.T))


def hent(kilde, eksempel, fil, *kanaler):
    if kilde == "raa":
        sti = MAPPE / "raadata" / ("sim_" + eksempel + ".csv")
        print("SIMULERT OPPTAK", sti.name)
    elif kilde == "egen":
        sti = filsti(fil)
        print("EGET OPPTAK", sti.name)
    else:
        raise ValueError('Velg "sim" (tabell), "raa" (simulert opptak) eller "egen".')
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
    data["tid_s"] = data["elapsed_ms"] / 1000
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


def bil(data, omkrets, fortegn=(-1, -1), periode_ms=50, del_s=None):
    """Kontroller råtider før vi velger et sammenhengende stykke."""
    data["omkrets_mm"] = maal(omkrets, "målt hjulomkrets i mm")
    vinkler(data, fortegn)
    t, s = data["tid_s"], data["p4_range_mm"]
    dt = np.diff(data["elapsed_ms"])
    grense = 1.75 * maal(periode_ms, "ønsket måleintervall i ms")
    if not len(dt):
        raise ValueError("Ta opp hele turen.")
    print("Tidssteg i ms (min, median, maks)", min(dt), np.median(dt), max(dt))
    print("Like avstander på rad (antall)", sum(np.diff(s) == 0))
    feil = (s >= 2550) | (s <= 0)
    if feil.any():
        print("Sjekk ekko (bl.a. 2550 mm) ved tid i s", t[feil])
    if (dt > grense).any():
        print("Tidshull etter (s)", t[:-1][dt > grense])
    valgt = np.ones(len(t), dtype=bool)
    if del_s is not None:
        start, slutt = del_s
        valgt = (start <= t) & (t <= slutt)
    if valgt.sum() < 3 or feil[valgt].any() or np.any(np.diff(data["elapsed_ms"][valgt]) > grense):
        raise ValueError("Velg en sammenhengende del uten hull eller feil ekko, eller mål på nytt.")
    return dict(tid_s=t[valgt], avstand_mm=s[valgt], omkrets_mm=omkrets,
                B_grad=data["B_grad"][valgt], C_grad=data["C_grad"][valgt])
