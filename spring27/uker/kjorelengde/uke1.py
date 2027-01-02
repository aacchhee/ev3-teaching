from verktoy.bilturer import vis_turer
from maalinger import maalinger

def hjulavstand(omkrets, vinkel_B, vinkel_C):
    # Begge tellerne går ned når bilen rygger.
    snitt = (vinkel_B + vinkel_C) / 2
    return -omkrets * snitt / 360

resultat = vis_turer(maalinger, hjulavstand)
