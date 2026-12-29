#!/usr/bin/env pybricks-micropython
"""P3 A. Finner veien til målet med Laplaces ligning."""
from robot import *

# '#' er vegg, 'M' er mål og 'S' er start. Øverste linje er lengst nord.
KART = ["#########",
        "#...#..M#",
        "#...#...#",
        "#.......#",
        "#S..#...#",
        "#########"]
RUTE = 25
NABOER = [(0, 1, 0), (-1, 0, 90), (0, -1, 180), (1, 0, -90)]  # rad, kolonne, kurs

fri = [(i, j) for i in range(len(KART)) for j in range(len(KART[0]))
       if KART[i][j] != "#"]
mal = [(i, j) for i, j in fri if KART[i][j] == "M"][0]
start = [(i, j) for i, j in fri if KART[i][j] == "S"][0]


def ny_verdi(ost, nord, vest, sor):
    # Den diskrete Laplace-ligningen for ett punkt.
    return 1


def los_laplace(runder):
    u = [[1.0] * len(KART[0]) for _ in KART]
    u[mal[0]][mal[1]] = 0.0
    for _ in range(runder):
        for i, j in fri:
            if (i, j) != mal:
                u[i][j] = ny_verdi(*[u[i + di][j + dj] for di, dj, _ in NABOER])
    return u


def neste(u, i, j):
    """Returner (rad, kolonne, kurs) til naborute med lavest verdi."""
    return i, j, 0


def main():
    begynn("leilighet")
    u = los_laplace(400)
    i, j = start
    na = 0                      # kursen roboten har nå
    vei = [(i, j)]
    while (i, j) != mal and len(vei) < 40:
        i, j, k = neste(u, i, j)
        if (i, j) == vei[-1]:
            vis("Vi står fast")
            break
        snu((k - na + 180) % 360 - 180)
        na = k
        kjor(RUTE)
        vei.append((i, j))
        logg(i, j, u[i][j])
    vis("Ruter: " + str(len(vei) - 1))
    lagre("felt.csv", "rad,kolonne,u")
    return vei


if __name__ == "__main__":
    main()
