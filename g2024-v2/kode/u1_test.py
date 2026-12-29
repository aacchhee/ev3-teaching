#!/usr/bin/env pybricks-micropython
"""Uke 1. Viser alle sensorene, og kjører så et kvadrat på 50 cm."""
from robot import *

begynn("gulv")
for _ in range(20):
    vis("lys " + str(lys_ned()) + "  avst " + str(avstand()))
    vis("trykk " + str(trykk(1)) + "  vinkel " + str(retning()))
    vent(0.5)
vis("batteri " + str(batteri()) + " V")

for side in range(4):
    kjor(50)
    snu(90)
pip()
