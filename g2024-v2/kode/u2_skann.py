#!/usr/bin/env pybricks-micropython
"""Uke 2 og P1. Måler lyset i et rutenett og lagrer x, y og lys.

Fargesensoren peker oppover. Sett roboten i hjørnet (0, 0) med nesa
langs x-aksen.
"""
from robot import *

NX, NY, STEG = 9, 7, 15      # antall punkter og avstand i cm

begynn("lamper", start=(0, 0, 0))
for j in range(NY):
    for i in range(NX):
        # Annenhver rad kjøres mot venstre.
        kolonne = i if j % 2 == 0 else NX - 1 - i
        vent(0.2)
        logg(kolonne * STEG, j * STEG, lys_opp())
        if i < NX - 1:
            kjor(STEG)
    if j < NY - 1:
        sving = 90 if j % 2 == 0 else -90
        snu(sving)
        kjor(STEG)
        snu(sving)
lagre("landskap.csv", "x_cm,y_cm,lys")
