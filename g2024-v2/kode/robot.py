"""Enkle robotkommandoer til prosjektene i g2024-v2.

Den samme filen brukes på EV3-klossen og på datamaskinen.

* På klossen (EV3 MicroPython 2.0) styrer den motorer og leser sensorer.
* På datamaskinen bruker den simulator.py, slik at dere kan prøve programmet
  før dere har en robot foran dere.

Enheter: centimeter, grader, sekunder. Positiv vinkel er MOT klokka,
som i matematikken.
"""
try:
    from pybricks.hubs import EV3Brick
    PAA_KLOSSEN = True
except ImportError:
    PAA_KLOSSEN = False

# --- Mål på roboten. Rett disse etter kalibreringen i kapittel 1. ---
HJUL = 5.6      # hjulets diameter i cm
SPOR = 12.0     # avstand mellom hjulene i cm
GYRO = True     # sett False på en robot uten gyrosensor
NXT_AVSTAND = False   # sett True hvis port 4 har en NXT-ultralydsensor
# Standardporter: motor B venstre, C høyre. Sensor 1 trykk, 2 farge,
# 3 gyro (eller trykk nr. 2 / NXT-lyssensor), 4 ultralyd.

_logg = []

if PAA_KLOSSEN:
    from pybricks.ev3devices import (Motor, ColorSensor, GyroSensor,
                                     TouchSensor, UltrasonicSensor)
    from pybricks import nxtdevices
    from pybricks.parameters import Port, Color, Button
    from pybricks.robotics import DriveBase
    from pybricks.tools import wait, StopWatch

    _ev3 = EV3Brick()
    _klokke = StopWatch()
    _sensorporter = {1: Port.S1, 2: Port.S2, 3: Port.S3, 4: Port.S4}
    _motorporter = {"A": Port.A, "B": Port.B, "C": Port.C, "D": Port.D}
    _deler = {}

    def _del(navn, lag):
        """Kobler til en sensor eller motor første gang den brukes."""
        if navn not in _deler:
            _deler[navn] = lag()
        return _deler[navn]

    def _base():
        return _del("base", lambda: DriveBase(
            motor("B"), motor("C"), HJUL * 10, SPOR * 10))

    def motor(bokstav):
        return _del("motor" + bokstav, lambda: Motor(_motorporter[bokstav]))

    def _gyro():
        return _del("gyro", lambda: GyroSensor(Port.S3))

    def begynn(verden, start=None):
        """Viser navnet og venter på midtknappen. Hold roboten i ro."""
        vis(verden)
        vis("Midtknapp starter")
        while not knapp():
            wait(10)
        while knapp():
            wait(10)
        if GYRO and trenger_gyro(verden):
            _gyro()
        _base()
        nullstill()

    def trenger_gyro(verden):
        """Port 3 har en annen sensor i disse forsøkene."""
        return verden not in ("ring", "stovsuger", "varme", "motor", "pendel")

    def kjor(cm):
        _base().straight(cm * 10)
        _base().stop()

    def snu(grader):
        if not GYRO:
            _base().turn(-grader)   # Pybricks regner med klokka
            _base().stop()
            return
        mal = _gyro().angle() - grader
        while True:
            rest = mal - _gyro().angle()
            if abs(rest) <= 1:
                break
            fart_na = max(15, min(90, 2 * abs(rest)))
            _base().drive(0, fart_na if rest > 0 else -fart_na)
            wait(10)
        _base().stop()

    def fart(cm_per_s, grader_per_s=0):
        _base().drive(cm_per_s * 10, -grader_per_s)

    def stopp():
        _base().stop()

    def strekning():
        return _base().distance() / 10

    def retning():
        if GYRO:
            return -_gyro().angle()
        return -_base().angle()

    def hjul():
        """Hvor langt venstre og høyre hjul har rullet, i cm."""
        omkrets = 3.14159265 * HJUL
        return (motor("B").angle() / 360 * omkrets,
                motor("C").angle() / 360 * omkrets)

    def nullstill():
        _logg.clear()
        if "base" in _deler:
            _base().reset()
        for bokstav in "BC":
            if "motor" + bokstav in _deler:
                motor(bokstav).reset_angle(0)
        if "gyro" in _deler:
            _gyro().reset_angle(0)
        _klokke.reset()

    def _farge():
        return _del("farge", lambda: ColorSensor(Port.S2))

    def lys_ned():
        return _farge().reflection()

    def lys_opp():
        return _farge().ambient()

    def lys_nxt():
        return _del("nxtlys", lambda: nxtdevices.LightSensor(Port.S3)).reflection()

    def avstand():
        klasse = nxtdevices.UltrasonicSensor if NXT_AVSTAND else UltrasonicSensor
        return _del("avstand", lambda: klasse(Port.S4)).distance() / 10

    def trykk(port=1):
        return _del("trykk" + str(port),
                    lambda: TouchSensor(_sensorporter[port])).pressed()

    def temperatur(port):
        return _del("temp" + str(port), lambda: nxtdevices.TemperatureSensor(
            _sensorporter[port])).temperature()

    def energi():
        """Energimåleren: (lagret energi i J, effekt inn i W, effekt ut i W)."""
        maler = _del("energi", lambda: nxtdevices.EnergyMeter(Port.S1))
        return maler.storage(), maler.input()[2] / 1000, maler.output()[2] / 1000

    def knapp():
        return Button.CENTER in _ev3.buttons.pressed()

    def batteri():
        return _ev3.battery.voltage() / 1000

    def tid():
        return _klokke.time() / 1000

    def vent(sekunder):
        wait(int(1000 * sekunder))

    def kraft(bokstav, prosent):
        """Setter motorkraften direkte, uten fartsregulering."""
        motor(bokstav).dc(prosent)

    def vinkel(bokstav):
        return motor(bokstav).angle()

    def slipp(bokstav):
        """Lar motoren rulle fritt."""
        motor(bokstav).stop()

    def vis(tekst):
        _ev3.screen.print(tekst)
        print(tekst)

    def lampe(farge):
        _ev3.light.on({"rod": Color.RED, "gronn": Color.GREEN,
                       "oransje": Color.ORANGE}[farge])

    def pip():
        _ev3.speaker.beep()

else:
    from simulator import (begynn, kjor, snu, fart, stopp, strekning, retning,
                           hjul, nullstill, lys_ned, lys_opp, lys_nxt, avstand,
                           trykk, temperatur, energi, knapp, batteri, tid, vent,
                           kraft, vinkel, slipp, vis, lampe, pip)


def les_tilstand():
    """De fem sensorsvarene til støvsugeren (kapittel 5).

    Tersklene 35, 40 og 7.2 er valg. Mål hos dere og endre dem.
    """
    return {
        "battery_ok": batteri() > 7.2,
        "bin_full": trykk(3),
        "human_present": avstand() < 40,
        "pet_detected": trykk(1),
        "room_dirty": lys_ned() < 35,
    }


def logg(*verdier):
    """Tar vare på én rad i minnet. Vi skriver til fil etter kjøringen."""
    _logg.append(verdier)


def lagre(filnavn, overskrift):
    """Skriver radene til en CSV-fil og tømmer loggen."""
    with open(filnavn, "w") as fil:
        fil.write(overskrift + "\n")
        for rad in _logg:
            fil.write(",".join([str(round(v, 3)) if isinstance(v, float)
                                else str(v) for v in rad]) + "\n")
    vis("Lagret " + filnavn + ": " + str(len(_logg)) + " rader")
    del _logg[:]
