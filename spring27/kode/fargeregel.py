from karusell import vis_karusell

kilde = "raa"
kontroll = False

def forslag(farge, plass):
    # Bevisst logikkfeil for uke 11. Bare til tabellen.
    r = farge == "rod"
    b = farge == "bla"
    a = plass != 10
    return r or (b and a)

resultat = vis_karusell(kilde, forslag, kontroll)
