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
    if null is None or trinn is None or not np.isfinite([null, trinn]).all() or 0 in trinn:
        raise ValueError("Mål null og trinn med fortegn for B og C.")
    if kilde == "egen" and any(k in d for k in ("v_ready", "v_row", "v_col")):
        klar = d.get("v_ready")
        if (klar is None or len(klar) < 3 or not np.all(klar[-2:] == 2)
                or np.any(klar[np.flatnonzero(klar == 2)[0]:] != 2)):
            raise ValueError("Skanningen ble ikke ferdig. Behold hele opptaket til ready viser 2.")
    indeks = stopp(d, ["B_deg", "C_deg"], "p3_light_pct")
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
    if null is None or forhold is None or 0 in forhold or not np.isfinite(forhold).all():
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
        if np.shape(referanse) != (2,) or not np.isfinite(referanse).all():
            raise ValueError("Fyll inn eget nullpar for " + navn)
        print(navn, "null (motorgrader C, B)", referanse, "utveksling", forhold)
        if "v_ferdig" in d or "v_ready" in d:
            avsluttet(d)
            if ("v_ready" not in d or "p1_pressed" not in d or d["p1_pressed"][0] != 1
                    or not np.isin(d["p1_pressed"], [0, 1]).all()
                    or tuple(forhold) != (-3, 5)
                    or tuple(referanse) != (d["C_deg"][0]-195, d["B_deg"][0])
                    or abs(d["C_deg"][-1]-d["C_deg"][0]+15) > 2
                    or abs(d["B_deg"][-1]-d["B_deg"][0]) > 2):
                raise ValueError("Sjekk kontakt, nullpar, utveksling og retur for " + navn)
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
