"""Sorteringskarusell · Papirforsøk. Feilregelen skal aldri styre en motor."""
from les import les, np

from diskret import skive


def vis_karusell(kilde, forslag=None, kontroll=False, *, farger=None, grader=None, runder=()):
    if kilde == "egen" and len(runder) <= int(kontroll):
        raise ValueError("Legg inn fil og avleste plasser for hver runde.")
    if kilde == "raa":
        runder = [("", []), ("", [])]
    if kilde == "sim":
        d = les(kilde, "sorteringskarusell_kontroll" if kontroll else "sorteringskarusell")
    else:
        if kilde == "egen" and kontroll and runder[0][0] == runder[1][0]:
            raise ValueError("Bruk en ny kalibreringsrunde.")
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


def vis_rute(kilde, rute, sperret, *, rutefil="", observerte=(), farger=None, grader=None):
    plass = 0
    print("Start", plass, "Sperrede plasser", sperret)
    if kilde == "egen":
        logg = skive(kilde, False, (rutefil, observerte), farger, grader, hel=False)
        if not np.array_equal(np.rint(np.diff(logg["motor_grad"])/grader), rute):
            raise ValueError("Målte hopp avviker fra ruta.")
        print("Avleste plasser", logg["plass"], "Motorgrader", logg["motor_grad"])
    for lengde in rute:
        neste = (plass + lengde) % 12
        if lengde not in (2, 5) or neste in sperret:
            print("Sjekk hoppet fra", plass)
            break
        plass = neste
        print("Beregnet stopp", plass)
