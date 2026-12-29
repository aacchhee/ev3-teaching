#!/usr/bin/env pybricks-micropython
"""Tegner en ellipse ved å styre etter krumningen."""
import math
from robot import *

A, B = 40, 25       # halvakser i cm
FART = 8            # cm/s


def krumning(t):
    """Krumningen til r(t) = (A cos t, B sin t)."""
    return 0


def lengde_per_t(t):
    """|r'(t)|, altså cm buelengde per enhet t."""
    return math.sqrt(A**2 * math.sin(t)**2 + B**2 * math.cos(t)**2)


begynn("gulv")
H = 0.05
t = 0.0
while t < 2 * math.pi:
    fart(FART, 57.2958 * FART * krumning(t))
    vent(H)
    t += FART * H / lengde_per_t(t)
stopp()
vis("Buelengde " + str(round(strekning(), 1)) + " cm")
