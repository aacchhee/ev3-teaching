#!/usr/bin/env pybricks-micropython
"""P3 A. Måler hvor mange frie ruter det er i fire retninger."""
from robot import *

RUTE = 25       # cm


def frie_ruter(avst):
    # Roboten står midt i en rute. Fra midten til kanten er det RUTE/2 cm.
    return 0


begynn("leilighet")
for navn in ("øst", "nord", "vest", "sør"):
    d = avstand()
    vis(navn + ": " + str(round(d)) + " cm, " + str(frie_ruter(d)) + " frie ruter")
    logg(navn, d, frie_ruter(d))
    snu(90)
lagre("kart.csv", "retning,avstand_cm,frie_ruter")
