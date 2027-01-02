from verktoy.karusell import vis_karusell
from maalinger import maalinger

kontroll = False

def forslag(farge, plass):
    # Bevisst logikkfeil for uke 11. Bare til tabellen.
    r = farge == "rod"
    b = farge == "bla"
    a = plass != 10
    return r or (b and a)

resultat = vis_karusell(maalinger, forslag, kontroll)
