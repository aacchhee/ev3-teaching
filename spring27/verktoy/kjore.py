"""Fra turer med kjørebasen til målinger på gulv og papir."""
import numpy as np

from les import les
from opptak import bil, hent, maal, vinkler


def innstilling(d, felt, notat):
    if felt in d:
        kjent = d[felt][np.isfinite(d[felt])]
        if len(kjent):
            if notat is None:
                notat = kjent[0]
            if not np.allclose(kjent, notat):
                raise ValueError(f"Sjekk {felt} mot forsøksnotatet.")
    return notat


def turserie(kilde, kontroll, oppsett, omkrets, fortegn):
    if kilde == "raa":
        notat = les("sim", "kjorelengde_notat_kontroll" if kontroll else "kjorelengde_notat")
        oppsett = zip(notat["forsok"], notat["paadrag_pct"],
                      notat["varighet_s"], notat["baand_mm"])
        omkrets, fortegn = 176, (-1, -1)
    rader = []
    for navn, p, tid, baand in oppsett:
        try:
            d = hent(kilde, "kjorelengde_" + navn, navn, "p4_range_mm", "B_deg", "C_deg", stille=True)
            tur = bil(d, omkrets, fortegn, stille=True)
            p = innstilling(d, "v_power_pct", p)
            tid = innstilling(d, "v_duration_s", tid)
            maal(tid, "planlagt varighet i sekunder")
            if tur["tid_s"][-1] - tur["tid_s"][0] < tid:
                raise ValueError("Opptaket er kortere enn den planlagte kjøretiden.")
            if maal(p, "pådrag i prosent") > 100:
                raise ValueError("Sjekk pådraget.")
            maal(baand, "målebånd i mm")
            for felt in ["B_grad", "C_grad"]:
                v = tur[felt]
                if len(v) < 7 or np.ptp(v[:3]) > 1 or np.ptp(v[-3:]) > 1:
                    raise ValueError("Ta opp fra ro til ro, inkludert bremsingen.")
            s = tur["avstand_mm"]
            rader.append((navn, tur["tid_s"][-1], p, tid, np.median(s[:3]), np.median(s[-3:]),
                          -tur["B_grad"][-1], -tur["C_grad"][-1], baand, omkrets))
        except ValueError as feil:
            raise ValueError(f"{navn} · {feil}") from feil
    if not rader or len(set(r[0] for r in rader)) != len(rader):
        raise ValueError("Bruk ett opptak per tur, og skriv inn målebåndet for turene dere har tatt.")
    print("SIMULERTE OPPTAK" if kilde == "raa" else "EGNE OPPTAK", *(r[0] for r in rader))
    felt = "forsok tid_s paadrag_pct varighet_s start_mm slutt_mm B_grad C_grad baand_mm omkrets_mm"
    return {k: np.array(v) for k, v in zip(felt.split(), zip(*rader))}


def stripe(kilde, kontroll, navn, fil, merke, omkrets, fortegn, h):
    ref = "merker_og_smuss" + ("_kontroll" if kontroll else "") + "_" + navn
    d = hent(kilde, ref, fil, "p3_light_pct", "B_deg", "C_deg")
    if kilde == "raa":
        omkrets, merke, fortegn = 180, 0, (1, 1)
    if merke is None or not np.isfinite(merke) or merke < 0:
        raise ValueError("Oppgi kjørelengden ved nullmerket i mm.")
    vinkler(d, fortegn)
    x = maal(omkrets, "omkrets i mm") * (d["B_grad"] + d["C_grad"]) / 720 - merke
    if x[0] > 0 or x[-1] < 240 or np.any(np.diff(x) < 0):
        raise ValueError("Kjør én vei over hele stripa fra 0 til 240 mm.")
    sted, indeks = np.unique(x, return_inverse=True)
    if np.max(np.diff(sted)) > min(4, 2*h):
        raise ValueError("For stort hull langs arket. Sjekk farten.")
    lys = np.bincount(indeks, d["p3_light_pct"]) / np.bincount(indeks)
    gitter = np.arange(0, 240 + 1e-9, maal(h, "steg i mm"))
    return gitter, np.interp(gitter, sted, lys)
