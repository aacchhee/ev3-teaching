#!/usr/bin/env pybricks-micropython
"""Følger nivåkurven f = NIVAA på et gråtonet trykk."""
from robot import *

NIVAA = 60
FART = 5


def sving(lys):
    # Lyst er innenfor kurven. Vi kjører mot klokka rundt midten.
    # Hvor skal roboten svinge når det blir for lyst?
    return 0


begynn("graatone", start=(24.5, 0, 90))
while strekning() < 140:
    fart(FART, 16 + sving(lys_ned()))
    venstre, hoyre = hjul()
    logg(tid(), venstre, hoyre, lys_ned())
    vent(0.05)
stopp()
lagre("nivaakurve.csv", "t_s,venstre_cm,hoyre_cm,lys")
