#!/usr/bin/env pybricks-micropython
"""Uke 1. Kjører 100 cm. Mål hvor langt roboten virkelig kom."""
from robot import *

begynn("gulv")
kjor(100)
vis("Roboten tror: " + str(round(strekning(), 1)) + " cm")

HJUL_NA = 5.6     # verdien av HJUL i robot.py
MALT = 100.0      # skriv inn avstanden dere målte med målebånd, i cm


def ny_diameter(hjul, trodd, malt):
    # Finn hjuldiameteren som ville ha gitt riktig avstand.
    return hjul


vis("Ny HJUL: " + str(round(ny_diameter(HJUL_NA, 100.0, MALT), 3)))
