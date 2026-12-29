"""Les observasjoner. Ingen styring av utstyr."""
import numpy as np

from les import les
from opptak import hent, maal
from stopp import stopp


def farge(koder, verdi):
    if not koder or list(koder.values()).count("tom") != 1:
        raise ValueError("Kalibrer fargene, også tom plass.")
    return koder.get(verdi, "ukjent")


def naer(tider, ms):
    avstand = abs(tider - ms)
    valg = np.flatnonzero(avstand == min(avstand))
    if len(valg) != 1 or avstand[valg[0]] > 75:
        raise ValueError(f"Uklart hvilken måling som hører til {ms} ms.")
    return valg[0]


def skive(kilde, kontroll, opptak, koder, grader, hel=True):
    fil, sett = opptak
    if kilde == "raa":
        sett = list(range(12)) + [0]
        grader = 90
        koder = {1: "svart", 2: "bla", 3: "gronn", 4: "gul", 5: "rod", 6: "tom"}
    navn = "D1_kontroll" if kontroll else "D1"
    d = hent(kilde, navn, fil, "C_deg", "p3_color_id")
    maal(abs(grader) if grader is not None else None, "antall grader per plass")
    valg = stopp(d, ["C_deg"], "p3_color_id")
    if not len(valg) or len(valg) != len(sett) or not np.isin(sett, range(12)).all():
        raise ValueError("Sjekk antall stabile stopp og observerte plasser.")
    v = d["C_deg"][valg] - d["C_deg"][valg[0]]
    pos = v / grader
    if np.any(abs(pos - np.rint(pos)) > 0.15) or not np.array_equal(np.rint(pos) % 12, sett):
        raise ValueError("Motorvinkel og observert plass stemmer ikke overens.")
    if hel and (list(sett) != list(range(12)) + [0] or abs(pos[-1]-12) > 0.15):
        raise ValueError("Sjekk alle tolv plassene og returen til null.")
    farger = [farge(koder, id_nr) for id_nr in d["p3_color_id"][valg]]
    for ms, kode, tilstand in d.get("merker", []):
        if kode not in (1, 2, 3):
            raise ValueError("Ukjent kode for skiva.")
        k = naer(d["elapsed_ms"], ms)
        treff = np.flatnonzero((abs(d["elapsed_ms"][valg]-ms) <= 200) &
                               (d["C_deg"][valg] == d["C_deg"][k]))
        if len(treff) != 1:
            raise ValueError("Sjekk markør mot stabilt stopp.")
        plass = sett[treff[0]]
        if "v_place" in tilstand and tilstand["v_place"] != plass:
            raise ValueError("Plass i markøren avviker fra observert plass.")
        if kode != 1 and kontroll:
            print("Notert ved plass", plass, "godkjent" if kode == 2 else "avvist")
    return dict(plass=sett, motor_grad=v, farge=farger)


def brytere(d):
    front, bak = d["p1_pressed"], d["p2_pressed"]
    if not np.isin([front, bak], [0, 1]).all() or np.any(front + bak > 1):
        raise ValueError("Ugyldig eller motstridende brytersignal.")
    return front.astype(int), bak.astype(int)


def kai(kilde, fil, koder):
    d = hent(kilde, "D3_kai", fil, "p1_pressed", "p2_pressed", "p3_color_id")
    front, bak = brytere(d)
    if kilde == "raa":
        koder = {6: "tom"}
    if any(farge(koder, id_nr) != "tom" for id_nr in d["p3_color_id"]):
        raise ValueError("Bruk et eget opptak med tomt lasterom.")
    kontakt = bak - front
    tid, sted, type_ = [], [], []
    ventet = 1
    for i in np.flatnonzero(np.diff(kontakt)) + 1:
        gammel, ny = kontakt[i-1], kontakt[i]
        if (gammel and ny) or (ny and ny != ventet):
            raise ValueError("Sjekk rekkefølgen ved kaiene.")
        if ny:
            ventet *= -1
        tid.append(d["tid_s"][i])
        sted.append("V" if (gammel or ny) == 1 else "H")
        type_.append("ankomst" if ny else "avgang")
    if len(d["tid_s"]) > 1 and np.max(np.diff(d["tid_s"])) > 0.1 + 1e-9:
        raise ValueError("Tidshull på tomturen. Sjekk om en kontakt mangler.")
    if not len(kontakt) or kontakt[0] or type_.count("ankomst") < 5:
        raise ValueError("Start før første kontakt med V og mål minst to rundturer.")
    return dict(tid_s=np.array(tid), kai=np.array(sted), hendelse=np.array(type_))


HENDELSE = {1: "valg", 2: "avvist", 3: "avgang", 4: "ankomst", 5: "tidsavbrudd"}


def logg(d, notat, koder):
    front, bak = brytere(d)
    t = d["elapsed_ms"]
    rader = []
    tilstand = last = avgang = None
    if d.get("merker"):
        if notat:
            raise ValueError("Bruk enten markører eller egne notater.")
        notat = []
        for ms, kode, felt in d["merker"]:
            bits = [felt.get(n) for n in ("v_b", "v_u", "v_g", "v_k")]
            if not np.isin(bits, [0, 1]).all() or felt.get("v_cargo") not in range(5):
                raise ValueError("Ukjent tilstand eller last ved markør.")
            lastkode = ("tom", "ulv", "geit", "kaal", "ukjent")[int(felt["v_cargo"])]
            notat.append((ms, kode, "".join(str(int(b)) for b in bits), lastkode))
    if not notat:
        raise ValueError("Oppgi hendelser. Bevegelse alene viser ikke et valg.")
    for ms, kode, forrige, passasjer in notat:
        if kode not in HENDELSE or not np.isfinite(ms) or ms < 0 or (rader and ms < rader[-1][0]):
            raise ValueError("Sjekk hendelseskoder og rekkefølge.")
        if not isinstance(forrige, str) or len(forrige) != 4 or set(forrige) - set("01"):
            raise ValueError("Bruk fire biter i rekkefølgen BUGK.")
        if tilstand is None:
            tilstand = forrige
        if forrige != tilstand:
            raise ValueError("Tilstanden avviker fra siste bekreftede kode.")
        i = naer(t, ms)
        fra, til = (bak, front) if forrige[0] == "0" else (front, bak)
        if kode == 1:
            if last is not None or not fra[i]:
                raise ValueError("Sjekk valg og avgangskai.")
            last = farge(koder, d["p3_color_id"][i])
        if passasjer != last or last not in ("tom", "ulv", "geit", "kaal", "ukjent"):
            raise ValueError("Sjekk lasten mot farge og notat.")
        if kode == 2:
            if avgang is not None:
                raise ValueError("Avvisning etter avgang.")
            last = None
        elif kode == 3:
            if (not fra[i] or last == "ukjent" or avgang is not None
                    or farge(koder, d["p3_color_id"][i]) != last):
                raise ValueError("Uavklart avgang.")
            avgang = i
        elif kode in (4, 5):
            if avgang is None:
                raise ValueError("Mangler avgang.")
            if kode == 4:
                kanter = np.flatnonzero(np.diff(til[avgang:i+1]) == 1) + avgang + 1
                if np.any(np.diff(t[avgang:i+1]) > 100):
                    raise ValueError("Tidshull. Kan ikke bekrefte ankomst.")
                if (len(kanter) != 1 or not til[i] or abs(t[kanter[0]] - ms) > 75
                        or not np.any((fra[avgang:i] + til[avgang:i]) == 0)
                        or np.any(np.diff(fra[avgang:i+1]) > 0)):
                    raise ValueError("Mangler entydig ankomst ved riktig kai.")
                bits = list(forrige)
                bits[0] = str(1-int(bits[0]))
                if last != "tom":
                    j = ("tom", "ulv", "geit", "kaal").index(last)
                    if bits[j] != forrige[0]:
                        raise ValueError("Lasten var på feil side.")
                    bits[j] = bits[0]
                tilstand = "".join(bits)
            avgang = last = None
        rader.append((ms, HENDELSE[kode], forrige, passasjer, front[i], bak[i]))
    if avgang is not None:
        raise ValueError("Ufullstendig overfart. Siste bekreftede kode er " + tilstand)
    return rader, tilstand


def ferje(kilde, kontroll, proever, koder):
    if kilde == "raa":
        koder = {6: "tom", 5: "ulv", 2: "geit", 3: "kaal"}
        n = les("sim", "D3_notat_kontroll" if kontroll else "D3_notat")
        grupper = {}
        for navn, s, kode, bits, last in zip(n["forsok"], n["tid_s"], n["hendelse"], n["tilstand"], n["last"]):
            grupper.setdefault(navn, []).append((round(1000*s), int(kode), bits, last))
        proever = list(grupper.items())
    if not proever:
        raise ValueError("Fyll inn filnavn og notater for hver prøve.")
    rader = []
    for fil, notat in proever:
        d = hent(kilde, "D3_" + fil, fil, "p1_pressed", "p2_pressed", "p3_color_id")
        hendelser, _ = logg(d, notat, koder)
        for ms, navn, bits, last, front, bak in hendelser:
            rader.append((fil, ms / 1000, navn, bits, last, front, bak))
    felt = "forsok tid_s hendelse tilstand last front bak"
    return {k: np.array(v) for k, v in zip(felt.split(), zip(*rader))}
