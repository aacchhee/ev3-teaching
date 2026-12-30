from karusell import vis_karusell

kilde = "raa"
uke = 10
kontroll = False  # ny kalibreringsrunde i uke 11
hopp = 2          # uke 13
sperret = {10}    # uke 14. Bruk set() når alle plasser er åpne.
rute = []         # uke 14. Skriv hoppene mellom klammene.

# For egne målinger
farger = {}
grader = None
runder = [("", []), ("", [])]  # (fil, liste med avleste plasser)
rutefil = ""
observerte = []

def forslag(farge, plass):
    # Bevisst logikkfeil for uke 11. Bare til tabellen.
    r = farge == "rod"
    b = farge == "bla"
    a = plass != 10
    return r or (b and a)

resultat = vis_karusell(uke, kilde, forslag, kontroll, hopp, sperret, rute, farger,
                        grader, runder, rutefil, observerte)
