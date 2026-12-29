#!/usr/bin/env pybricks-micropython
"""Logger en pendel på en motor uten strøm (port A).

Start programmet mens pendelen henger rolig, slik at 0 er rett ned.
Løft den så og slipp.
"""
from robot import *

begynn("pendel")
while tid() < 12:
    logg(tid(), vinkel("A"))
    vent(0.02)
lagre("pendel.csv", "t_s,vinkel_grader")
