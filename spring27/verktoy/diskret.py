"""Les observasjoner. Ingen styring av utstyr."""
import numpy as np

from les import les
from opptak import hent, maal, avsluttet, ulike_filer
from stopp import stopp


def farge(koder, verdi):
    if not koder or list(koder.values()).count("tom") != 1:
        raise ValueError("Kalibrer fargene, også tom plass.")
    if not all(k in range(1, 8) for k in koder):
        raise ValueError("Bruk kalibrerte farge-ID-er 1–7. Ingen farge er ukjent.")
    return koder.get(verdi, "ukjent")


def naer(tider, ms, signaler=()):
    avstand = abs(tider - ms)
    valg = np.flatnonzero(avstand == min(avstand))
    # Et merke kan falle midt mellom to målinger mens ferja ligger ved kai.
    samme = (len(valg) == 2 and tider[valg[1]] - tider[valg[0]] <= 100
             and signaler and all(s[valg[0]] == s[valg[1]] for s in signaler))
    if avstand[valg[0]] > 75 or (len(valg) != 1 and not samme):
        raise ValueError(f"Uklart hvilken måling som hører til {ms} ms.")
    return valg[0]


def _skivestopp(d, valg, ms):
    # Et merke midt mellom to like avlesninger peker fortsatt på ett stopp.
    avstand = abs(d["elapsed_ms"] - ms)
    naermest = np.flatnonzero(avstand == avstand.min())
    treff = np.flatnonzero((avstand[valg] <= 200) & (d["C_deg"][valg] == d["C_deg"][naermest[0]]))
    if avstand.min() > 75 or len(treff) != 1:
        raise ValueError(f"Sjekk stoppmerket ved {ms} ms mot tidene i opptaket.")
    k = valg[treff[0]]
    for felt in ("C_deg", "p3_color_id", "v_ready", "v_place", "v_ferdig"):
        if felt in d and np.any(d[felt][naermest] != d[felt][k]):
            raise ValueError(f"Sjekk {felt} ved stoppmerket etter {ms} ms.")
    return treff[0]


def skive(kilde, kontroll, opptak, koder, grader, hel=True):
    fil, sett = opptak
    if kilde == "raa":
        sett = list(range(12)) + [0]
        grader = 90
        koder = {1: "svart", 2: "bla", 3: "gronn", 4: "gul", 5: "rod", 6: "tom"}
    navn = "sorteringskarusell_kontroll" if kontroll else "sorteringskarusell"
    d = hent(kilde, navn, fil, "C_deg", "p3_color_id")
    if grader is None and "v_fortegn" in d:
        grader = 90 * d["v_fortegn"][-1]
    maal(abs(grader) if grader is not None else None, "antall grader per plass")
    if any(k in d for k in ("v_ferdig", "v_place", "v_ready")):
        avsluttet(d)
        if "v_ready" not in d or "v_place" not in d or abs(grader) != 90 or not d["merker"]:
            raise ValueError("Kontroller retning, målevinduer og stoppmerker for skiva.")
    valg = stopp(d, ["C_deg"], "p3_color_id")
    if not len(valg) or len(valg) != len(sett) or not np.isin(sett, range(12)).all():
        raise ValueError("Sjekk antall stabile stopp og observerte plasser.")
    if not np.isin(d["p3_color_id"][valg], range(8)).all():
        raise ValueError("Sjekk farge-ID ved stopp. Sensoren skal gi et heltall fra 0 til 7.")
    v = d["C_deg"][valg] - d["C_deg"][valg[0]]
    pos = v / grader
    avvik = np.flatnonzero((abs(pos - np.rint(pos)) > 0.15) | (np.rint(pos) % 12 != sett))
    if len(avvik):
        i = avvik[0]
        raise ValueError(f"Etter {i} hopp viser motoren {v[i]:g}° fra start. "
                         f"Sjekk observert plass {sett[i]} og fortegnet i grader.")
    if hel and (list(sett) != list(range(12)) + [0] or abs(pos[-1]-12) > 0.15):
        raise ValueError("Sjekk alle tolv plassene og returen til null.")
    farger = [farge(koder, id_nr) for id_nr in d["p3_color_id"][valg]]
    if "v_ferdig" in d and (np.any(abs(v - np.rint(pos)*grader) > 2)
            or not np.isin(np.diff(np.rint(pos)), [1, 2, 3, 5]).all()):
        raise ValueError("Sjekk hopplengde og avvik fra planlagt stopp.")
    neste, vurdert = 0, False
    for ms, kode, tilstand in d.get("merker", []):
        if kode not in (1, 2, 3):
            raise ValueError("Ukjent kode for skiva.")
        i = _skivestopp(d, valg, ms)
        if "v_ready" in d and (tilstand.get("v_ready") != 1 or tilstand.get("v_ferdig") != 0
                               or d["v_ferdig"][valg[i]] != 0):
            raise ValueError(f"Merket ved {ms} ms ligger utenfor målevinduet.")
        if kode == 1:
            if i != neste:
                raise ValueError("Sjekk rekkefølgen på stoppmerkene.")
            neste += 1
            vurdert = False
        elif i != neste-1 or vurdert:
            raise ValueError("Beslutningen må høre til ett stopp.")
        else:
            vurdert = True
        plass = sett[i]
        if "v_place" in tilstand and tilstand["v_place"] != plass:
            raise ValueError("Plass i markøren avviker fra observert plass.")
        if kode != 1 and kontroll:
            print("Notert ved plass", plass, "godkjent" if kode == 2 else "avvist")
    if d["merker"] and neste != len(sett):
        raise ValueError("Mangler stoppmerke.")
    if "v_place" in d and not np.array_equal(d["v_place"][valg], sett):
        raise ValueError("Sjekk registrert plass ved hvert stopp.")
    return dict(plass=sett, motor_grad=v, farge=farger, grader=grader)


def brytere(d):
    front, bak = d["p1_pressed"], d["p2_pressed"]
    if not np.isin([front, bak], [0, 1]).all() or np.any(front + bak > 1):
        raise ValueError("Ugyldig eller motstridende brytersignal.")
    return front.astype(int), bak.astype(int)


def kai(kilde, fil, koder, rundturer=6):
    d = hent(kilde, "ferje_kai", fil, "p1_pressed", "p2_pressed", "p3_color_id")
    front, bak = brytere(d)
    if kilde == "raa":
        koder = {6: "tom"}
        rundturer = 3
    if "v_ferdig" in d or "v_feilkode" in d:
        ferjestatus(d, 1)
        if d["merker"] or rundturer != 6:
            raise ValueError("Bruk eget opptak av seks rundturer uten last.")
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
    if not len(kontakt) or kontakt[0] or rundturer < 2 or kontakt[-1] != 1 or (
            type_.count("ankomst") != 2*rundturer+1 or type_.count("avgang") != 2*rundturer):
        raise ValueError("Ufullstendig rutetid. Sjekk antall hele rundturer fra og til V.")
    if "v_ferdig" in d:
        # Hvert strekk mellom to kaier krever at begge hjulene ruller.
        kanter = np.flatnonzero(np.diff(kontakt)) + 1
        for hjul in ("B_deg", "C_deg"):
            if hjul in d:
                for fra, til in zip(kanter[1::2], kanter[2::2]):
                    if not np.isfinite(d[hjul][fra:til+1]).all() or np.ptp(d[hjul][fra:til+1]) == 0:
                        raise ValueError(f"Sjekk {hjul}. Hjulet må rulle mellom kaiene.")
    return dict(tid_s=np.array(tid), kai=np.array(sted), hendelse=np.array(type_))


HENDELSE = {1: "valg", 2: "avvist", 3: "avgang", 4: "ankomst", 5: "tidsavbrudd"}


def ferjestatus(d, forventet):
    avsluttet(d, forventet)
    feil = d.get("v_feilkode")
    if feil is None or not np.all(feil[-2:] == 0) or np.any(feil[np.isfinite(feil)] != 0):
        raise ValueError("Ufullstendig forsøk. Sjekk feilkoden.")


def utrygg(bits):
    bonde, ulv, geit, kaal = bits
    return bonde != geit and geit in (ulv, kaal)


def logg(d, notat, koder, *, bare_valg=False):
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
        i = naer(t, ms, (front, bak, d["p3_color_id"]))
        fra, til = (bak, front) if forrige[0] == "0" else (front, bak)
        if kode == 1:
            if d.get("merker") and utrygg(forrige):
                raise ValueError("Utrygg startkode. Sjekk hvem som er igjen uten bonden.")
            if last is not None or not fra[i]:
                raise ValueError("Sjekk valg og avgangskai.")
            valg = i
            last = farge(koder, d["p3_color_id"][i])
        if passasjer != last or last not in ("tom", "ulv", "geit", "kaal", "ukjent"):
            raise ValueError("Sjekk lasten mot farge og notat.")
        if kode in (2, 3):
            if not fra[valg:i+1].all() or np.any(np.diff(t[valg:i+1]) > 100):
                raise ValueError("Sjekk kontakten med avgangskaia fra valg til beslutning.")
        if kode == 2:
            if avgang is not None:
                raise ValueError("Avvisning etter avgang.")
            last = None
        elif kode == 3:
            if (last == "ukjent" or avgang is not None
                    or np.any(d["p3_color_id"][valg:i+1] != d["p3_color_id"][valg])):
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
                # Lasten kan tas ut etter ankomst. Sjekk fram til første kontakt.
                farger = d["p3_color_id"][avgang:kanter[0]+1]
                if np.any(farger != farger[0]):
                    raise ValueError("Lasten endret seg før ankomst. Siste bekreftede kode er " + tilstand)
                bits = list(forrige)
                bits[0] = str(1-int(bits[0]))
                if last != "tom":
                    j = ("tom", "ulv", "geit", "kaal").index(last)
                    if bits[j] != forrige[0]:
                        raise ValueError("Lasten var på feil side.")
                    bits[j] = bits[0]
                if d.get("merker") and utrygg(bits):
                    raise ValueError("Utrygg overfart. Sjekk last og startkode. Siste bekreftede kode er " + tilstand)
                tilstand = "".join(bits)
            avgang = last = None
        rader.append((ms, HENDELSE[kode], forrige, passasjer, front[i], bak[i]))
    rekkefolge = [rad[1] for rad in notat]
    if "v_ferdig" in d or "v_feilkode" in d:
        try:
            if not d["merker"] or rekkefolge not in ([1, 2], [1, 3, 4]):
                raise ValueError("Sjekk valg, avvisning eller hele overfarten.")
            ferjestatus(d, 2 if rekkefolge == [1, 2] else 1)
            for navn, bit in zip(("v_b", "v_u", "v_g", "v_k"), tilstand):
                if navn not in d or d[navn][-1] != int(bit):
                    raise ValueError("Kontroller sluttkoden.")
            if rekkefolge[-1] == 2 and not fra[i:].all():
                raise ValueError("Ferja mistet kontakten med kaia etter avvisning.")
            if rekkefolge[-1] == 4 and (not til[i:].all() or farge(koder, d["p3_color_id"][-1]) != "tom"):
                raise ValueError("Kontroller kai og lossing.")
        except ValueError as feil:
            raise ValueError(f"Ufullstendig forsøk. Siste bekreftede kode er {tilstand}. {feil}") from feil
    if last is not None and not (bare_valg and rekkefolge == [1] and not d.get("merker")):
        raise ValueError("Ufullstendig forsøk. Siste bekreftede kode er " + tilstand)
    if 5 in rekkefolge:
        print("Tidsavbrudd. Ingen fullført overfart. Siste bekreftede kode", tilstand)
    return rader, tilstand


def ferje(kilde, kontroll, proever, koder):
    if kilde == "raa":
        koder = {6: "tom", 5: "ulv", 2: "geit", 3: "kaal"}
        n = les("sim", "ferje_notat_kontroll" if kontroll else "ferje_notat")
        grupper = {}
        for navn, s, kode, bits, last in zip(n["forsok"], n["tid_s"], n["hendelse"], n["tilstand"], n["last"]):
            grupper.setdefault(navn, []).append((round(1000*s), int(kode), bits, last))
        proever = list(grupper.items())
    if not proever:
        raise ValueError("Fyll inn filnavn og notater for hver prøve.")
    if kilde == "egen":
        ulike_filer(*(fil for fil, _ in proever))
    rader = []
    for fil, notat in proever:
        d = hent(kilde, f"ferje_{fil}", fil, "p1_pressed", "p2_pressed", "p3_color_id")
        try:
            if kilde == "egen" and d["merker"] and not {"v_ferdig", "v_feilkode"} <= d.keys():
                raise ValueError("Opptaket mangler ferdig og feilkode. Huk av begge i Registrer data og ta opp på nytt.")
            hendelser, _ = logg(d, notat, koder, bare_valg=not kontroll)
        except ValueError as feil:
            raise ValueError(f"{fil} · {feil}") from feil
        if len(hendelser) == 1:
            print("Bare valg ved kai. Ingen overfart.")
        for ms, navn, bits, last, front, bak in hendelser:
            rader.append((fil, ms / 1000, navn, bits, last, front, bak))
    felt = "forsok tid_s hendelse tilstand last front bak"
    return {k: np.array(v) for k, v in zip(felt.split(), zip(*rader))}
