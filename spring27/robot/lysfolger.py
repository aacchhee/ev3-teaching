# Lysfølger. Sjekk hele bevegelsen for hånd før start.
# Forsøk: 1 fram, 2 tilbake, 3 nett, 4 kontrollsteg.
# record: 1 touch, 3 ambient, B degrees, C degrees, 50 ms, 330 s, a0, b0, a1, b1, ready, ferdig
# names: ut, tilbake, nett, steg
# project: https://aacchhee.github.io/ev3-teaching/lysfolger.html
forsok = 1
a0 = 0
b0 = 0
a1 = 0
b1 = 0

ferdig = 0
vakt = 0
sving = "C"
vipp = "B"
# Hjem på 1, omgivelseslys på 3.
ready = 0
fart = 8


def feil():
    global vakt, ferdig
    robot.motor_stop("BC")
    vakt = 0
    ferdig = -1
    global ready
    ready = 0
    robot.led("red")
    robot.write("Sjekk. Prov igjen", 3)
    robot.wait(0.2)
    robot.stop("exit program")


def sjekk():
    if not robot.pressed(1, "released") or robot.button() != 0 or robot.timer() > 300:
        feil()
    c = robot.degrees(sving)
    b = robot.degrees(vipp)
    if c < -375 or c > -15 or abs(b) > 200:
        feil()


def flytt(akse, maal):
    global ready, vakt
    sjekk()
    her = robot.degrees(sving)
    if akse == 2:
        her = robot.degrees(vipp)
    retning = 1
    if maal < her:
        retning = -1
    frist = robot.timer() + 9
    sist = robot.timer()
    if abs(maal - her) > 1:
        ready = 0
        vakt = robot.timer() + 0.075
        if akse == 1:
            robot.motor_start_at(sving, retning * fart)
        else:
            robot.motor_start_at(vipp, retning * fart)
        for sjekk_nr in range(1900):
            sjekk()
            ny = robot.degrees(sving)
            if akse == 2:
                ny = robot.degrees(vipp)
            if (ny - her) * retning < 0 or robot.timer() > frist or robot.timer() - sist > 0.35:
                feil()
            if ny != her:
                sist = robot.timer()
                her = ny
            if (maal - her) * retning <= 1:
                break
            vakt = robot.timer() + 0.075
            robot.wait(0.005)
        robot.motor_stop("BC")
        vakt = 0
        robot.wait(0.15)
        her = robot.degrees(sving)
        if akse == 2:
            her = robot.degrees(vipp)
    sjekk()
    if abs(maal - her) > 2:
        feil()


def punkt(a, b):
    global ready
    cmaal = -195 - 3 * a
    bmaal = round(5 * b)
    if cmaal < -375 or cmaal > -15 or abs(bmaal) > 200:
        feil()
    flytt(2, bmaal)
    flytt(1, cmaal)
    c = robot.degrees(sving)
    v = robot.degrees(vipp)
    lav = 100
    hoy = 0
    for nr in range(10):
        for tid in range(8):
            sjekk()
            if robot.degrees(sving) != c or robot.degrees(vipp) != v:
                feil()
            if abs(c - cmaal) > 2 or abs(v - bmaal) > 2:
                feil()
            robot.wait(0.01)
        if nr >= 5:
            verdi = robot.ambient(3)
            if not (verdi > 0 and verdi < 100):
                feil()
            if verdi < lav:
                lav = verdi
            if verdi > hoy:
                hoy = verdi
            if lav <= 0 or hoy >= 100 or hoy - lav > 4:
                feil()
            ready = 1


robot.reset_timer()
robot.motor_brake("BC", "brake")
if forsok < 1 or forsok > 4 or int(forsok) != forsok or fart != 8:
    feil()
if forsok == 4:
    if abs(a0) > 45 or abs(b0) > 27 or abs(a1) > 60 or abs(b1) > 40:
        feil()
    if abs(a0 - 15 * round(a0 / 15)) > 0.01 or abs(b0 - 40 * round(3 * b0 / 40) / 3) > 0.01:
        feil()
    if abs(a1 - a0) <= 2 and abs(b1 - b0) <= 2:
        feil()
# Start ved første kontakt med 1 og vannrett B. Frigjør for hånd.
if not robot.pressed(1, "pressed") or robot.button() != 0:
    feil()
robot.reset_degrees("BC")
robot.led("orange")
while robot.pressed(1, "pressed"):
    if robot.degrees(sving) <= -21 or robot.degrees(sving) > 0 or robot.timer() > 10:
        feil()
    robot.wait(0.01)
# Still C mellom -18 og -15 ved merket. Trykk og slipp midtknappen.
while not robot.button_is("center", "pressed"):
    robot.write(robot.degrees(sving), 1)
    robot.write(robot.degrees(vipp), 2)
    if robot.degrees(sving) < -24 or robot.degrees(sving) > 0 or abs(robot.degrees(vipp)) > 1:
        feil()
    if not robot.pressed(1, "released") or robot.timer() > 22:
        feil()
    robot.wait(0.01)
while robot.button_is("center", "pressed"):
    if robot.timer() > 24:
        feil()
    robot.wait(0.01)
sjekk()
if robot.timer() > 24 or robot.degrees(sving) > -15 or robot.degrees(sving) < -18 or abs(robot.degrees(vipp)) > 1:
    feil()
robot.led("green")
if forsok == 4:
    punkt(a0, b0)
    punkt(a1, b1)
else:
    rader = 1
    if forsok == 3:
        rader = 7
    for rad in range(rader):
        beta = 0
        if forsok == 3:
            beta = (rad - 3) * 40 / 3
        for kol in range(9):
            alfa = -60 + 15 * kol
            if forsok == 2 or rad % 2 == 1:
                alfa = -alfa
            punkt(alfa, beta)
# Til vannrett før retur mot bryteren. Aldri kjør inn i bryteren.
flytt(2, 0)
flytt(1, -15)
for slutt in range(30):
    sjekk()
    if abs(robot.degrees(vipp)) > 2 or abs(robot.degrees(sving) + 15) > 2:
        feil()
    robot.wait(0.01)
robot.motor_stop("BC")
ready = 0
ferdig = 1
robot.image("tick")
robot.wait(0.2)
robot.stop("exit program")

# Egen vakt på klossen hvis en avlesning blokkerer under kjøring.
with robot.start():
    robot.wait(0.02)
    for vaktrunde in range(17000):
        stopp_tid = vakt
        if stopp_tid > 0 and robot.timer() > stopp_tid:
            robot.motor_stop("BC")
            robot.stop_others()
            feil()
        robot.wait(0.02)
    robot.motor_stop("BC")
    robot.stop_others()
    feil()
