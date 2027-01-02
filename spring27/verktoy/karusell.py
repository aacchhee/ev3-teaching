"""Sorteringskarusell · Papirforsøk. Feilregelen skal aldri styre en motor."""
from itertools import zip_longest

from les import les, med_maalinger, np
from diskret import skive
from opptak import ulike_filer


HEL_RUNDE = [*range(12), 0]


def runder(farger, rute):
    return dict(farger=farger, runder=[("runde1", HEL_RUNDE), ("runde2", HEL_RUNDE)])


def egen_rute(farger, rute):
    return dict(farger=farger, rutefil="rute", observerte=rute)


@med_maalinger(runder)
def vis_karusell(kilde, forslag=None, kontroll=False, *, farger=None, grader=None, runder=()):
    if kilde == "egen" and len(runder) <= int(kontroll):
        raise ValueError("Legg inn fil og avleste plasser for hver runde.")
    if kilde == "raa":
        runder = [("", []), ("", [])]
    if kilde == "sim":
        d = les(kilde, "sorteringskarusell_kontroll" if kontroll else "sorteringskarusell")
    else:
        if kilde == "egen" and kontroll:
            ulike_filer(runder[0][0], runder[1][0])
        d = skive(kilde, kontroll, runder[int(kontroll)], farger, grader)
    print("Rad   Motorgrader   Plass   Farge")
    for i, farge in enumerate(d["farge"]):
        plass = int(d["plass"][i])
        print(i+1, d["motor_grad"][i], plass, farge, end="  ")
        if forslag is not None:
            print("Forslag", forslag(farge, plass))
        else:
            print()
    return dict(d=d)


@med_maalinger(egen_rute)
def vis_rute(kilde, rute, sperret, *, rutefil="", observerte=(), farger=None, grader=None):
    plass = 0
    print("Start", plass, "Sperrede plasser", sperret)
    if kilde == "egen":
        logg = skive(kilde, False, (rutefil, observerte), farger, grader, hel=False)
        print("Avleste plasser", logg["plass"], "Motorgrader", logg["motor_grad"])
        maalte = np.rint(np.diff(logg["motor_grad"]) / logg["grader"]).astype(int)
        for nr, (plan, maalt) in enumerate(zip_longest(rute, maalte, fillvalue="mangler"), 1):
            if plan != maalt:
                raise ValueError(f"Første avvik ved hopp {nr}. Planlagt lengde {plan}, målt lengde {maalt}.")
    for lengde in rute:
        neste = (plass + lengde) % 12
        if lengde not in (2, 5) or neste in sperret:
            print("Sjekk hoppet fra", plass)
            break
        plass = neste
        print("Beregnet stopp", plass)
