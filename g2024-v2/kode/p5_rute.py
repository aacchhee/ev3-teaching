#!/usr/bin/env pybricks-micropython
"""P5. Finner og kjører en korteste vei mellom to rom."""
from robot import *

# Rommene ligger på et rutenett. Tallene er (kolonne, rad), én rute er 40 cm.
STED = {"dokk": (0, 0), "gang": (1, 0), "bad": (2, 0),
        "bod": (0, 1), "stue": (1, 1), "kontor": (2, 1),
        "balkong": (0, 2), "kjokken": (1, 2), "verksted": (2, 2)}
DORER = [("dokk", "gang"), ("dokk", "bod"), ("gang", "bad"), ("bad", "kontor"),
         ("kontor", "stue"), ("bod", "stue"), ("bod", "balkong"),
         ("stue", "kjokken"), ("balkong", "kjokken"), ("kjokken", "verksted")]
RUTE = 40
KURS = {(1, 0): 0, (0, 1): 90, (-1, 0): 180, (0, -1): -90}


def lag_naboer(dorer):
    naboer = {rom: [] for rom in STED}
    for a, b in dorer:
        naboer[a].append(b)
        naboer[b].append(a)
    return naboer


def korteste_vei(naboer, start, mal):
    """Listen av rom fra start til mål, eller None når målet ikke kan nås."""
    # Bruk en kø. forrige[rom] er rommet vi kom fra første gang.
    return None


def kjor_vei(vei):
    kurs_na = 0
    for a, b in zip(vei, vei[1:]):
        dx, dy = STED[b][0] - STED[a][0], STED[b][1] - STED[a][1]
        kurs = KURS[(dx, dy)]
        snu((kurs - kurs_na + 180) % 360 - 180)
        kjor(RUTE)
        kurs_na = kurs
        vis("Framme i " + b)


def main():
    begynn("gulv")
    vei = korteste_vei(lag_naboer(DORER), "dokk", "verksted")
    vis("Vei: " + str(vei))
    if vei:
        kjor_vei(vei)
    return vei


if __name__ == "__main__":
    main()
