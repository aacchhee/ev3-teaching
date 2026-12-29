#!/usr/bin/env pybricks-micropython
"""P3 B. Logger tre NXT-temperatursensorer på staven (port 1, 2 og 3)."""
from robot import *

MINUTTER = 20

begynn("varme")
while tid() <= MINUTTER * 60:
    logg(tid(), temperatur(1), temperatur(2), temperatur(3))
    vent(30)
lagre("stav.csv", "t_s,T1_C,T2_C,T3_C")
