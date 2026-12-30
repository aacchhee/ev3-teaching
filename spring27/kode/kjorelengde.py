from bilturer import vis_turer

kilde = "raa"
kontroll = False
fast_tid = True  # False gir i stedet fast pådrag

# For egne målinger
omkrets_mm = None
fortegn = (-1, -1)
# (fil, pådrag i %, planlagt tid i s, målebånd i mm)
turer = []
nye_turer = []


def hjulavstand(omkrets, vinkel_B, vinkel_C):
    # Begge tellerne går ned når bilen rygger.
    snitt = (vinkel_B + vinkel_C) / 2
    return -omkrets * snitt / 360


resultat = vis_turer(kilde, fast_tid, kontroll, turer, nye_turer, omkrets_mm, fortegn,
                     hjulavstand)
