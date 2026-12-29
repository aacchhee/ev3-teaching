#!/usr/bin/env pybricks-micropython
"""Setter på 60 % kraft og logger vinkelen til en fri motor (port A)."""
from robot import *

begynn("motor")
kraft("A", 60)
while tid() < 1:
    logg(tid(), vinkel("A"))
    vent(0.01)
slipp("A")
while tid() < 1.5:
    logg(tid(), vinkel("A"))
    vent(0.01)
lagre("motor.csv", "t_s,vinkel_grader")
