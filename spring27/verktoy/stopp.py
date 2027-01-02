"""Velg én avlesning per stabilt stopp."""
import numpy as np

from opptak import hent, avsluttet


def stopp(d, motorer, sensor):
    vinkler = np.column_stack([d[m] for m in motorer])
    flytting = np.any(np.diff(vinkler, axis=0) != 0, axis=1)
    if "v_ready" in d:
        klar = d["v_ready"] == 1
        flytting |= klar[1:] != klar[:-1]
    grupper = np.split(np.arange(len(vinkler)), np.flatnonzero(flytting) + 1)
    valgt = []
    for gruppe in grupper:
        if len(gruppe) < 3:
            continue
        siste = gruppe[-3:]
        if "v_ready" in d and not np.all(d["v_ready"][siste] == 1):
            continue
        if np.max(np.diff(d["elapsed_ms"][siste])) > 100:
            raise ValueError("Tidshull ved stopp. Sjekk opptaket.")
        lys = d[sensor][siste]
        if sensor.endswith("_pct"):
            if min(lys) < 0 or max(lys) > 100 or np.ptp(lys) > 4:
                raise ValueError("Sjekk lys ved stopp, tid i s " + str(d["tid_s"][siste[-1]]))
        elif np.ptp(lys) != 0:
            raise ValueError("Ustabil fargekode ved stopp.")
        valgt.append(siste[-1])
    return np.array(valgt, dtype=int)


def skann(kilde, prosjekt, ark, fil, null, trinn, kontroll):
    d = hent(kilde, prosjekt + "_" + ark, fil, "B_deg", "C_deg", "p3_light_pct")
    if kilde == "raa":
        null, trinn = (25, 80), (32, -21)
    variabler = {"v_ready", "v_row", "v_col"}
    automatisk = kilde == "egen" and not variabler.isdisjoint(d)
    if automatisk:
        if not variabler.issubset(d):
            raise ValueError("Velg alle tre variablene row, col og ready i A1_B2.py.")
        klar = d["v_ready"]
        if d["elapsed_ms"][0] != 0 or not all(np.isnan(d[k][0]) for k in variabler):
            raise ValueError("Behold hele opptaket fra første rad med tomme programvariabler.")
        kjent = klar[np.isfinite(klar)]
        if len(kjent) < 3 or kjent[0] != 0 or not np.isin(kjent, [0, 1, 2]).all():
            raise ValueError("Sjekk v_ready. Verdiene skal starte på 0 og bare være 0, 1 eller 2.")
        if not np.all(klar[-2:] == 2) or np.any(np.diff((klar == 2).astype(int)) < 0):
            raise ValueError("Skanningen ble ikke ferdig. De to siste radene skal ha v_ready = 2.")
        if any(np.any(d[k][klar == 2] != 10) for k in ("v_row", "v_col")):
            raise ValueError("Skanningen skal ende i rute (10,10).")
        # Ett målevindu per rute. En grads bevegelse kan dele ett vindu i to grupper.
        grenser = np.flatnonzero(np.diff(np.r_[False, klar == 1, False]))
        vinduer = grenser.reshape(-1, 2)
        if len(vinduer) != 121:
            raise ValueError(f"Fant {len(vinduer)} målevinduer med v_ready = 1. Vi trenger 121.")
        if null is None:
            # Skanningen går fra rute (0,0) til (10,10). Endringen delt på ti gir ett trinn.
            klare = [vinduer[0, 0], vinduer[-1, 1] - 1]
            null, slutt = np.column_stack([d["B_deg"], d["C_deg"]])[klare]
            trinn = (slutt - null) / 10
            print("Nullpunkt (grader B, C)", null, "Trinn per rute", trinn)
    if (np.shape(null) != (2,) or np.shape(trinn) != (2,)
            or not np.isfinite([null, trinn]).all() or 0 in trinn):
        raise ValueError(f"Mål null og trinn med fortegn for B og C i {ark}.")
    indeks = stopp(d, ["B_deg", "C_deg"], "p3_light_pct")
    if automatisk:
        for fra, til in vinduer:
            if any(np.ptp(d[k][fra:til]) != 0 for k in ("v_row", "v_col")):
                raise ValueError("Sjekk v_row og v_col. Ruten skal være den samme under hele stoppet.")
            if any(np.ptp(d[k][fra:til]) > 1 for k in ("B_deg", "C_deg")):
                raise ValueError("Vogna eller arket beveget seg under avlesningen.")
        siste = vinduer[:, 1] - 1
        if not np.isin(siste, indeks).all():
            raise ValueError("Sjekk at de tre siste avlesningene i hvert målevindu er stabile.")
        indeks = siste
    if len(indeks) != 121:
        raise ValueError(f"Fant {len(indeks)} stabile stopp. Sjekk alle 121.")
    pos = np.column_stack([d[m][indeks] for m in ("B_deg", "C_deg")])
    ruter = (pos - null) / trinn
    x, y = np.rint(ruter).astype(int).T
    if (np.max(abs(ruter - np.rint(ruter))) > 0.25 or
            not np.isin([x, y], range(11)).all() or len(set(zip(x, y))) != 121):
        raise ValueError("Sjekk trinn og null. Vi trenger 121 ulike rutemidtpunkt.")
    if not np.array_equal(y, np.repeat(np.arange(11), 11)) or not np.array_equal(
            x, np.concatenate([np.arange(11)[::(-1)**j] for j in range(11)])):
        raise ValueError("Sjekk radskift og vekslende retning på skanningen.")
    for felt, tall in (("v_row", y), ("v_col", x)):
        if felt in d and not np.all(d[felt][indeks] == tall):
            raise ValueError(f"Sjekk {felt} mot vinklene.")
    if prosjekt == "fjellkartlegging":
        skjult = np.array([(i, j) in {(3, 7), (4, 8), (2, 9)} for i, j in zip(x, y)])
    else:
        skjult = np.isin(y, [4, 5, 6]) & np.isin(x, [1, 2, 3, 7, 8, 9])
    print(ark, "Arbeid", sum(~skjult), "Kontroll", sum(skjult))
    velg = skjult if kontroll else ~skjult
    bilde = np.full((11, 11), np.nan)
    bilde[y[velg], x[velg]] = d["p3_light_pct"][indeks[velg]]
    return bilde


def lysflate(kilde, filer, null, forhold, alfa, beta, prove=None, maal=None, *, sveip=False):
    if kilde == "raa":
        null, forhold = (30, 80), (3, -5)
    if forhold is None or 0 in forhold or not np.isfinite(forhold).all():
        raise ValueError("Fyll inn null og utveksling for C og B.")
    if prove:
        if kilde == "raa":
            valg = dict(steg1=(5, 0), steg2=(0, 5), steg3=(5, 5), steg4=(-5, 0), steg5=(0, -5))
            if prove not in valg:
                raise ValueError("Velg steg1 til steg5.")
            maal = [(0, 0), valg[prove]]
        if maal is None or np.shape(maal) != (2, 2):
            raise ValueError("Skriv planlagt start og slutt som to vinkelpar.")
        plan = {prove: maal}
    elif sveip:
        plan = {"sveip1": [(a, 0) for a in alfa], "sveip2": [(a, 0) for a in reversed(alfa)]}
    else:
        plan = {"nett": [(a, b) for b in beta for a in alfa]}
    rader = []
    for navn, retninger in plan.items():
        d = hent(kilde, "lysfolger_" + navn, filer.get("steg" if prove else navn, ""),
                 "C_deg", "B_deg", "p3_ambient_pct")
        referanse = null.get("steg" if prove else navn) if isinstance(null, dict) else null
        if null is None and "v_ferdig" in d:
            # Opptaket starter der bryteren slår inn, 65 grader fra rett fram.
            referanse = (d["C_deg"][0] - 195, d["B_deg"][0])
        if np.shape(referanse) != (2,) or not np.isfinite(referanse).all():
            raise ValueError("Fyll inn eget nullpar for " + navn)
        print(navn, "null (motorgrader C, B)", tuple(map(float, referanse)), "utveksling", forhold)
        if "v_ferdig" in d or "v_ready" in d:
            avsluttet(d)
            if ("v_ready" not in d or "p1_pressed" not in d or d["p1_pressed"][0] != 1
                    or not np.isin(d["p1_pressed"], [0, 1]).all()
                    or tuple(forhold) != (-3, 5)
                    or tuple(referanse) != (d["C_deg"][0]-195, d["B_deg"][0])
                    or np.any(abs(d["C_deg"][-2:]-d["C_deg"][0]+15) > 2)
                    or np.any(abs(d["B_deg"][-2:]-d["B_deg"][0]) > 2)):
                raise ValueError("Sjekk kontakt, nullpar, utveksling og retur for " + navn)
            if np.any(np.diff(d["p1_pressed"]) > 0):
                raise ValueError(f"Bryter 1 fikk ny kontakt i {navn}. Sjekk returen og mål på nytt.")
            if np.any((d["v_ready"] == 1) & (d["v_ferdig"] != 0)):
                raise ValueError(f"Sjekk målevinduene og avslutningen i {navn}.")
        valg = stopp(d, ["C_deg", "B_deg"], "p3_ambient_pct")
        if len(valg) != len(retninger):
            raise ValueError(f"{navn} har {len(valg)} stabile stopp. Sjekk planen.")
        for nr, k in enumerate(valg):
            if "v_ferdig" in d and (d["p1_pressed"][k] or not 0 < d["p3_ambient_pct"][k] < 100):
                raise ValueError("Kontakt eller mettet lys ved stopp.")
            a = (d["C_deg"][k] - referanse[0]) / forhold[0]
            b = (d["B_deg"][k] - referanse[1]) / forhold[1]
            treff = np.flatnonzero(np.max(abs(np.array(retninger) - [a, b]), axis=1) <= 1)
            if len(treff) != 1:
                raise ValueError(f"Sjekk mål og retning ved {a:.2f}°, {b:.2f}°.")
            x, y = retninger[treff[0]]
            if navn != "nett" and (x, y) != tuple(retninger[nr]):
                raise ValueError("Sjekk retningen på sveipet eller steget.")
            if "v_ferdig" in d:
                rekkefolge = nr if navn != "nett" or nr//9 % 2 == 0 else nr//9*9 + 8-nr%9
                if (tuple(retninger[rekkefolge]) != (x, y)
                        or max(abs(round(x*forhold[0]) - (d["C_deg"][k]-referanse[0])),
                               abs(round(y*forhold[1]) - (d["B_deg"][k]-referanse[1]))) > 2):
                    raise ValueError("Sjekk mål og rekkefølge på stoppene.")
            rader.append((navn, x, y, d["p3_ambient_pct"][k], max(abs(x-a), abs(y-b))))
    print("Største vinkelavvik (°)", round(max(r[-1] for r in rader), 2))
    return {k: np.array(v) for k, v in zip(["forsok", "alfa_grad", "beta_grad", "lys_pct"], zip(*rader))}
