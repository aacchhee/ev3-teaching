#!/usr/bin/env pybricks-micropython
"""Utforsker et ukjent kart med dybde-først-søk og kommer tilbake."""
from robot import *

RUTE = 25
KURS = [(0, 1, 0), (90, 0, 1), (180, -1, 0), (270, 0, -1)]
STOPP_ETTER = 40


def vend(til):
    global kurs_na
    snu((til - kurs_na + 180) % 360 - 180)
    kurs_na = til


kurs_na = 0


def utforsk(sted, naboer):
    """Besøker alle ruter som kan nås fra sted. naboer fylles ut underveis."""
    naboer[sted] = []
    for kurs, dx, dy in KURS:
        vend(kurs)
        if avstand() < RUTE:
            continue                    # vegg
        neste = (sted[0] + dx, sted[1] + dy)
        naboer[sted].append(neste)
        # Kjør til neste hvis den er ny, utforsk derfra og kom tilbake.
        pass


def main():
    begynn("leilighet")
    naboer = {}
    utforsk((0, 0), naboer)
    vis("Fant " + str(len(naboer)) + " ruter")
    return naboer


if __name__ == "__main__":
    main()
