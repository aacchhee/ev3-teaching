"""En enkel simulator med de samme kommandoene som roboten.

Målingene her er regnet ut, ikke målt. Skriv alltid «simulert» i rapporten når
tallene kommer herfra. Ekte roboter glir, og ekte sensorer støyer mer.
"""
import math
import os
import random

LAMPER = [(30.0, 65.0, 55.0, 24.0), (90.0, 35.0, 40.0, 20.0)]  # x, y, styrke, bredde
RING_RADIUS = 60.0                 # cm
LEILIGHET = ["#########",
             "#...#...#",
             "#...#...#",
             "#.......#",
             "#...#...#",
             "#########"]
RUTE = 25.0                        # cm per rute i kartet
LAPP = [4, 7, 1]                   # romnummer 47 og kontrollsifferet på lappen


class _Verden:
    pass


v = _Verden()


def begynn(verden, start=None, fro=1):
    """Velg verden: lamper, ring, leilighet, lapp, gulv, stovsuger, varme,
    skive, graatone, motor, pendel eller sol."""
    starter = {"lamper": (60, 10, 90), "ring": (RING_RADIUS, 0, 90),
               "leilighet": (1.5 * RUTE, 1.5 * RUTE, 0), "skive": (30, 0, 90),
               "graatone": (20, 0, 90)}
    v.navn = verden
    v.x, v.y, v.th = start or starter.get(verden, (0, 0, 0))
    v.fro = random.Random(fro)
    v.lampe, v.skjerm = None, []
    v.motor = {}
    v.krasj = False
    nullstill()


def nullstill():
    v.t = 0.0
    v.s = v.venstre = v.hoyre = 0.0
    v.th0 = v.th
    v.fart, v.sving = 0.0, 0.0
    v.motor = {}
    if v.navn == "pendel":
        v.motor["A"] = [50.0, 0.0, 0.0]   # vinkel, vinkelfart, kraft


def _stoy(bredde):
    return v.fro.gauss(0, bredde)


def _steg(dt):
    """Flytter roboten dt sekunder med den farten den har nå."""
    th = math.radians(v.th + v.sving * dt / 2)
    x, y = v.x + v.fart * dt * math.cos(th), v.y + v.fart * dt * math.sin(th)
    if v.navn == "leilighet" and _vegg(x, y):
        v.krasj = True
    else:
        v.x, v.y = x, y
    v.th += v.sving * dt
    v.s += v.fart * dt
    halv = math.radians(v.sving) * 12.0 / 2
    v.venstre += (v.fart - halv) * dt
    v.hoyre += (v.fart + halv) * dt
    v.t += dt
    for navn, m in v.motor.items():
        if v.navn == "pendel" and navn == "A":
            a = -(981 / 20.0) * math.sin(math.radians(m[0])) * 180 / math.pi
            a -= 0.25 * m[1] + (60 if m[1] > 0 else -60 if m[1] < 0 else 0)
            if abs(m[1]) < 3 and abs(m[0]) < 1.5:
                m[1] = 0.0
            else:
                m[1] += a * dt
        else:
            m[1] += (9.0 * m[2] - m[1]) / 0.08 * dt
        m[0] += m[1] * dt


def vent(sekunder):
    steg = max(1, int(round(sekunder / 0.005)))
    if v.navn == "varme":            # ingenting beveger seg, så vi kan hoppe
        v.t += sekunder
        return
    for _ in range(steg):
        _steg(sekunder / steg)


def kjor(cm):
    v.fart, v.sving = (15.0 if cm >= 0 else -15.0), 0.0
    vent(abs(cm) / 15.0)
    v.fart = 0.0


def snu(grader):
    v.fart, v.sving = 0.0, (90.0 if grader >= 0 else -90.0)
    vent(abs(grader) / 90.0)
    v.sving = 0.0
    v.th += _stoy(0.3)


def fart(cm_per_s, grader_per_s=0):
    v.fart, v.sving = max(-40.0, min(40.0, cm_per_s)), grader_per_s


def stopp():
    v.fart = v.sving = 0.0


def strekning():
    return v.s


def retning():
    return round(v.th - v.th0)


def hjul():
    return v.venstre, v.hoyre


def _prosent(verdi):
    return int(max(0, min(100, round(verdi))))


def lampelys(x, y):
    """Lyset fra de to lampene, uten støy."""
    return 8 + sum(a * math.exp(-((x - x0)**2 + (y - y0)**2) / (2 * b * b))
                   for x0, y0, a, b in LAMPER)


def graatone(x, y):
    """Trykket med kjent formel: lyst i midten av arket, mørkere utover."""
    return 90 - 0.05 * (x * x + 2 * y * y)


def lys_opp():
    if v.navn == "lamper":
        return _prosent(lampelys(v.x, v.y) + _stoy(0.4))
    return _prosent(12 + _stoy(0.5))


def stripene(sifre):
    """Startstripene 1, 0 og fire striper per siffer (1 er svart)."""
    return [1, 0] + [int(tegn) for siffer in sifre for tegn in "{:04b}".format(siffer)]


def lys_ned():
    hvit, svart = 62, 8
    if v.navn == "ring":
        d = math.hypot(v.x, v.y) - RING_RADIUS
        return _prosent(35 + 27 * math.tanh(d / 0.8) + _stoy(0.8))
    if v.navn == "skive":
        d = (v.x / 30)**2 + (v.y / 20)**2 - 1
        return _prosent(35 + 27 * math.tanh(15 * d) + _stoy(0.8))
    if v.navn == "graatone":
        return _prosent(graatone(v.x, v.y) + _stoy(0.4))
    if v.navn == "lapp":
        n = int(math.floor((v.x - 5) / 1.0))
        rad = stripene(LAPP)
        svart_her = 0 <= n < len(rad) and rad[n]
        return _prosent((svart if svart_her else hvit) + _stoy(1.5))
    if v.navn == "stovsuger":
        return svart if _scene()[4] else hvit
    return _prosent(hvit + _stoy(1))


def lys_nxt():
    return lys_ned()


def _vegg(x, y):
    rad, kolonne = int(y // RUTE), int(x // RUTE)
    return LEILIGHET[len(LEILIGHET) - 1 - rad][kolonne] == "#"


def _foran():
    """Plassen til roboten foran. Den bremser fra 10 til 12 sekunder."""
    t = v.t
    kjort = 12 * min(t, 10) + 12 * max(0, t - 12)
    return 45 + kjort


def avstand():
    if v.navn == "ring":
        return max(0.0, round(_foran() - v.s + _stoy(0.2), 1))
    if v.navn == "leilighet":
        th = math.radians(v.th)
        d = 0.0
        while d < 250 and not _vegg(v.x + d * math.cos(th), v.y + d * math.sin(th)):
            d += 0.5
        return d
    if v.navn == "stovsuger":
        return 20.0 if _scene()[2] else 120.0
    return 255.0


def _scene():
    """De 32 oppstillingene i en blandet rekkefølge, fem sekunder hver."""
    n = (13 * int(v.t // 5) + 5) % 32
    return [bool(n >> k & 1) for k in range(4, -1, -1)]


def trykk(port=1):
    if v.navn == "stovsuger":
        return _scene()[1 if port == 3 else 3]
    return False


def batteri():
    if v.navn == "stovsuger":
        return 7.9 if _scene()[0] else 6.9
    return 7.9


def _stav():
    sti = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "stav.csv")
    with open(sti) as fil:
        return [[float(tall) for tall in linje.split(",")] for linje in list(fil)[1:]]


def temperatur(port):
    """Tre sensorer langs staven. Verdiene hentes fra data/stav.csv."""
    rad = min(_stav(), key=lambda r: abs(r[0] - v.t))
    return rad[port]


def energi():
    inn = 0.35 * max(0, math.cos(math.radians(v.th - 25)))
    return round(min(100, inn * v.t), 1), round(inn, 3), 0.0


def knapp():
    return False


def tid():
    return v.t


def _motor(bokstav):
    return v.motor.setdefault(bokstav, [0.0, 0.0, 0.0])


def kraft(bokstav, prosent):
    _motor(bokstav)[2] = prosent


def slipp(bokstav):
    _motor(bokstav)[2] = 0.0


def vinkel(bokstav):
    return int(round(_motor(bokstav)[0]))


def vis(tekst):
    v.skjerm.append(str(tekst))
    print(tekst)


def lampe(farge):
    v.lampe = farge


def pip():
    pass


begynn("gulv")
