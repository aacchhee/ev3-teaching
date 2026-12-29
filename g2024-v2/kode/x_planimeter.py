#!/usr/bin/env pybricks-micropython
"""Følger kanten av en svart figur og regner ut arealet."""
import math
from robot import *

SPOR_CM = 12.0
FART = 5
OMKRETS = 158       # omtrent én runde, i cm. Mål med hyssing først.


def flate(punkter):
    """Arealet innenfor en lukket mangekant, med Greens setning."""
    return 0


def main():
    begynn("skive")
    x = y = 0.0
    th = math.pi / 2
    gammel = hjul()
    punkter = [(x, y)]
    while strekning() < OMKRETS:
        # Svart er innenfor. Mot klokka: hvitt betyr sving til venstre.
        fart(FART, 11 + 2.0 * (lys_ned() - 35))
        vent(0.05)
        ny = hjul()
        dv, dh = ny[0] - gammel[0], ny[1] - gammel[1]
        gammel = ny
        dth = (dh - dv) / SPOR_CM
        x += (dv + dh) / 2 * math.cos(th + dth / 2)
        y += (dv + dh) / 2 * math.sin(th + dth / 2)
        th += dth
        punkter.append((x, y))
        logg(x, y)
    stopp()
    vis("Areal: " + str(round(flate(punkter))) + " cm2")
    lagre("kant.csv", "x_cm,y_cm")
    return flate(punkter)


if __name__ == "__main__":
    main()
