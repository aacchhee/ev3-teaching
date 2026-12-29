#!/usr/bin/env pybricks-micropython
"""Kjører en sirkel i lampelandskapet og logger lyset langs veien."""
from robot import *

RADIUS = 25     # cm
FART = 10       # cm/s

begynn("lamper", start=(85, 50, 90))
fart(FART, 57.2958 * FART / RADIUS)
while strekning() < 2 * 3.14159 * RADIUS:
    logg(57.2958 * strekning() / RADIUS, lys_opp())
    vent(0.1)
stopp()
lagre("sirkel.csv", "vinkel_grader,lys")
