#!/usr/bin/env pybricks-micropython
"""Kjører en sirkel og logger hjulene ti ganger i sekundet."""
from robot import *

begynn("gulv")
fart(12, 45)
while tid() < 8:
    venstre, hoyre = hjul()
    logg(tid(), venstre, hoyre, retning())
    vent(0.1)
stopp()
lagre("odometri.csv", "t_s,venstre_cm,hoyre_cm,gyro_grader")
