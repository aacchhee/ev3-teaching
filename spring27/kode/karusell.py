"""Sorteringskarusell · Papirforsøk. Feilregelen skal aldri styre en motor."""
from les import les, np

from diskret import skive


def vis_karusell(uke, kilde, forslag, kontroll, hopp, sperret, rute, farger, grader,
                 runder, rutefil, observerte):
    if uke in (10, 11):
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
            if uke == 11:
                print("Forslag", forslag(farge, plass))
            else:
                print()
    elif uke == 12:
        print("Tegn hopptabellen på papir. Bruk én rad per åpen plass.")
    elif uke == 13:
        print("Alle plasser er åpne. Fast hopp", hopp)
        for k in range(13):
            print("Steg", k, "plass", (k*hopp) % 12)
    elif uke == 14:
        plass = 0
        print("Start", plass, "Sperrede plasser", sperret)
        if kilde == "egen" and rutefil:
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
    else:
        raise ValueError("Velg uke 10 til 14.")
    return dict(d=d) if uke in (10, 11) else {}
