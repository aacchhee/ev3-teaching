import numpy as np
from fartsmaling import vis_fart

kilde = "raa"
fra_s = 2.9
til_s = 3.2
steg = 3
r = 0.25
h = 0.05  # sekunder

def fart(avstand, h):
    # Endring i avstand delt på tiden mellom to punkter.
    return np.diff(avstand) / h

resultat = vis_fart(kilde, fra_s, til_s, steg, r, h, fart=fart)
