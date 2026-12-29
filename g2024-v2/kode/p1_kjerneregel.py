#!/usr/bin/env pybricks-micropython
"""P1. Kjører rett fram med jevn fart og logger lyset underveis."""
from robot import *

FART = 10       # cm/s
RETNING = 45    # grader fra x-aksen

begynn("lamper", start=(20, 20, 0))
snu(RETNING)
nullstill()
fart(FART)
while strekning() < 80:
    logg(tid(), strekning(), lys_opp())
    vent(0.1)
stopp()
lagre("kjerneregel.csv", "t_s,s_cm,lys")
