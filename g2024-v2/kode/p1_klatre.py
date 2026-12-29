#!/usr/bin/env pybricks-micropython
"""P1. Roboten leter etter det lyseste stedet med gradienten."""
import math
from robot import *

H = 5           # avstand til prøvepunktene i cm
STEG = 12       # første skrittlengde i cm


def mal_langs(h):
    """Lyset h cm foran og h cm bak roboten. Roboten kommer tilbake."""
    kjor(h)
    foran = lys_opp()
    kjor(-2 * h)
    bak = lys_opp()
    kjor(h)
    return foran, bak


def derivert(foran, bak, h):
    # Regn ut sentraldifferansen.
    return 0


def kurs(fx, fy):
    # Finn retningen lyset øker raskest i, i grader fra x-aksen.
    return 0


def main():
    begynn("lamper", start=(60, 10, 0))
    steg = STEG
    gammelt = lys_opp()
    for n in range(25):
        foran, bak = mal_langs(H)
        fx = derivert(foran, bak, H)
        snu(90)
        foran, bak = mal_langs(H)
        fy = derivert(foran, bak, H)
        snu(-90)
        logg(n, fx, fy, gammelt, steg)
        if math.sqrt(fx * fx + fy * fy) < 0.12 or steg < 2:
            break
        vei = kurs(fx, fy)
        snu(vei)
        kjor(steg)
        snu(-vei)
        nytt = lys_opp()
        if nytt < gammelt:      # vi gikk for langt
            steg = steg / 2
        gammelt = nytt
    pip()
    vis("Ferdig etter " + str(n) + " steg. Lys " + str(lys_opp()))
    lagre("klatring.csv", "n,fx,fy,lys,steg_cm")


main()
