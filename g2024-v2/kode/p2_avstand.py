#!/usr/bin/env pybricks-micropython
"""P2. Roboten holder avstand til roboten foran."""
from robot import *

K = 0.5         # forsterkning, 1/s
PAUSE = 0.2     # tid mellom hver avgjørelse, h i sekunder
MIN_AVSTAND = 10    # cm
MAKS_FART = 20      # cm/s


def onsket_fart(avst):
    # Bruk K, MIN_AVSTAND og MAKS_FART. Farten skal aldri være negativ.
    return 0


begynn("ring")
while tid() < 30:
    avst = avstand()
    v = onsket_fart(avst)
    # Lys på linja er 35. Lysere betyr at vi er utenfor ringen.
    fart(v, 57.3 * v / 60 + 1.0 * (lys_ned() - 35))
    logg(tid(), strekning(), avst, v)
    # Vi styrer etter linja oftere enn vi velger ny fart.
    slutt = tid() + PAUSE
    while tid() < slutt:
        vent(0.02)
        fart(v, 57.3 * v / 60 + 1.0 * (lys_ned() - 35))
stopp()
lagre("avstand.csv", "t_s,s_cm,avstand_cm,fart_cm_s")
