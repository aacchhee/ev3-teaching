#!/usr/bin/env pybricks-micropython
"""P5. Leser stripene på en dørlapp og sjekker kontrollsifferet."""
from robot import *

BREDDE = 1.0        # stripebredde i cm
ANTALL = 14         # to startstriper og tolv datastriper


def les_lysverdier():
    fart(4)
    while strekning() < 22:
        logg(strekning(), lys_ned())
        vent(0.02)
    stopp()


def til_striper(maalinger):
    """Gjør (sted, lys) om til 14 tall. Svart er 1 og hvitt er 0."""
    lys = [l for s, l in maalinger]
    # Velg grensen mellom svart og hvitt ut fra målingene.
    grense = 0
    svarte = [s for s, l in maalinger if l < grense]
    if not svarte:
        return []
    forste = svarte[0]
    striper = []
    for n in range(ANTALL):
        midt = forste + (n + 0.5) * BREDDE
        naer = min(maalinger, key=lambda m: abs(m[0] - midt))
        striper.append(1 if naer[1] < grense else 0)
    return striper


def til_sifre(striper):
    """Fire striper gir ett siffer, for eksempel 0 1 0 1 -> 5."""
    data = striper[2:]
    return []


def gyldig(sifre):
    """Sant når alle er siffer 0-9 og 3a + b + c er delelig med 10."""
    return False


def main():
    begynn("lapp")
    les_lysverdier()
    from robot import _logg
    maalinger = list(_logg)
    lagre("lapp.csv", "s_cm,lys")
    striper = til_striper(maalinger)
    sifre = til_sifre(striper) if striper else []
    vis("Leste " + str(sifre))
    if gyldig(sifre):
        lampe("gronn")
        vis("Rom " + str(sifre[0]) + str(sifre[1]))
    else:
        lampe("rod")
        vis("Ugyldig lapp. Les på nytt")
    return sifre


if __name__ == "__main__":
    main()
