#!/usr/bin/env pybricks-micropython
"""Vender solcellepanelet og logger effekten (energimåler i port 1)."""
from robot import *

begynn("sol")
for n in range(19):
    vent(0.5)
    lagret, inn, ut = energi()
    logg(-90 + 10 * n, inn, lagret)
    snu(10)
lagre("sol.csv", "vinkel_grader,effekt_W,energi_J")
