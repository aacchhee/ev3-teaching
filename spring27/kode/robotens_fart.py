from fartsmaling import vis_fart
import numpy as np
from varme import glatt

kilde = "raa"   # "raa" = simulert opptak, "sim" = ferdig tabell, "egen" = egne filer
kontroll = False
steg = 3
r = 0.25
h = 0.05  # sekunder
fra_s = 2.9     # start på et utsnitt av turen
til_s = 3.2     # slutt på utsnittet

# For egne målinger
tur1 = ""       # f.eks. r"mine turer/første.csv"
tur2 = ""
omkrets_mm = None   # mål selv ved egne opptak
fortegn = (-1, -1)  # B og C avtar ved rygging
periode_ms = 50
del_s = None        # hele fila, eller f.eks. (0.1, 3.8) uten hull


def fart(avstand, h):
    # Endring i avstand delt på tiden mellom to punkter.
    return np.diff(avstand) / h


resultat = vis_fart(kilde, kontroll, steg, r, h, fra_s, til_s, tur1, tur2, omkrets_mm,
                    fortegn, periode_ms, del_s, fart)
