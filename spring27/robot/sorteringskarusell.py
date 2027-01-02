# Sorteringskarusell. Sjekk hele bevegelsen for hånd før start.
# Forsøk: 1 kalibrering, 2 faste hopp, 3 egen rute.
# record: 3 color, C degrees, 50 ms, 270 s, place, ready, ferdig, fortegn, events
# names: runde1, runde2, rute
# project: https://aacchhee.github.io/ev3-teaching/sorteringskarusell.html
forsok = 1
fortegn = 1  # Fortegn på C ved hånddreining fra 0 til 1.
hopp = 2
ganger = 1
rute = [2]
sperre = -1
# Vurder farge ved hvert stopp? 1 gir venstre = nei, høyre = ja.
vurder = 0

ferdig = 0
vakt = 0
skive = "C"
# Mål kodene først. 6 er eksempel på tom bakgrunn, 1–5 på kjente brikker.
tom = 6
fart = 10
place = 0
ready = 0


def feil():
    global vakt, ferdig
    robot.motor_stop(skive)
    vakt = 0
    ferdig = -1
    global ready
    ready = 0
    robot.led("red")
    robot.write("Sjekk. Prov igjen", 3)
    robot.wait(0.2)
    robot.stop("exit program")


def sjekk():
    if robot.timer() > 240 or (-fortegn * robot.degrees(skive)) < -5402 or (-fortegn * robot.degrees(skive)) > 2:
        feil()


def flytt(maal):
    global ready, vakt
    her = (-fortegn * robot.degrees(skive))
    frist = robot.timer() + 8
    sist = robot.timer()
    if maal >= her or maal < -5400 or robot.button() != 0:
        feil()
    sjekk()
    ready = 0
    vakt = robot.timer() + 0.075
    robot.motor_start_at(skive, fortegn * fart)
    for sjekk_nr in range(1700):
        sjekk()
        ny = (-fortegn * robot.degrees(skive))
        if ny > her or robot.timer() > frist or robot.timer() - sist > 0.35 or robot.button() != 0:
            feil()
        if ny != her:
            sist = robot.timer()
            her = ny
        if her <= maal + 1:
            break
        vakt = robot.timer() + 0.075
        robot.wait(0.01)
    robot.motor_stop(skive)
    vakt = 0
    robot.wait(0.15)


def les(maal):
    global ready
    her = (-fortegn * robot.degrees(skive))
    if abs(her - maal) > 2:
        feil()
    for nr in range(10):
        sjekk()
        if robot.button() != 0 or (-fortegn * robot.degrees(skive)) != her:
            feil()
        if nr == 5:
            idnr = robot.color(3)
            if not (idnr >= 0 and idnr <= 7):
                feil()
        if nr >= 5:
            if robot.color(3) != idnr:
                feil()
            ready = 1
        robot.wait(0.08)
    ukjent = 0
    if idnr == tom:
        robot.write("Tom", 1)
    elif idnr >= 1 and idnr <= 5:
        robot.write(idnr, 1)
    else:
        robot.write("Ukjent", 1)
        ukjent = 1
    valg = 0
    if vurder == 1:
        robot.led("orange")
        frist = robot.timer() + 6
        while robot.button() == 0:
            sjekk()
            if robot.timer() > frist or (-fortegn * robot.degrees(skive)) != her or robot.color(3) != idnr:
                feil()
            robot.wait(0.01)
        valg = robot.button()
        if valg == 3 and (ukjent == 1 or idnr == tom):
            feil()
        if valg != 1 and valg != 3:
            feil()
        while robot.button() != 0:
            if robot.timer() > frist:
                feil()
            robot.wait(0.01)
        robot.led("green")
    if (-fortegn * robot.degrees(skive)) != her or robot.color(3) != idnr:
        feil()
    robot.mark(1)
    if valg == 3:
        robot.mark(2)
    if valg == 1:
        robot.mark(3)
    robot.wait(0.09)
    if (-fortegn * robot.degrees(skive)) != her or robot.color(3) != idnr:
        feil()


robot.reset_timer()
robot.motor_brake(skive, "brake")
if fortegn != 1 and fortegn != -1:
    feil()
if forsok < 1 or forsok > 3 or int(forsok) != forsok or fart != 10:
    feil()
if tom < 6 or tom > 7 or int(tom) != tom:
    feil()
if vurder != 0 and vurder != 1:
    feil()
if sperre != -1 and sperre != 10:
    feil()
antall = 12
if forsok == 1 and sperre != -1:
    feil()
if forsok == 2:
    if sperre != -1 or ganger < 1 or ganger > 12 or int(ganger) != ganger:
        feil()
    antall = ganger
    if hopp != 1 and hopp != 2 and hopp != 3 and hopp != 5:
        feil()
if forsok == 3:
    antall = len(rute)
    if antall < 1 or antall > 12:
        feil()
    pos = 0
    for i in range(antall):
        steg = rute[i]
        if steg != 2 and steg != 5:
            feil()
        pos = (pos + steg) % 12
        if pos == sperre:
            feil()
# Still på null fra 11 før opptak. Bekreft med et nytt trykk.
if robot.button() != 0:
    feil()
robot.reset_degrees(skive)
robot.led("orange")
while not robot.button_is("center", "pressed"):
    if robot.timer() > 12 or (-fortegn * robot.degrees(skive)) != 0:
        feil()
    robot.wait(0.01)
while robot.button_is("center", "pressed"):
    if robot.timer() > 14:
        feil()
    robot.wait(0.01)
if (-fortegn * robot.degrees(skive)) != 0 or robot.timer() > 14:
    feil()
robot.led("green")
les(0)
felt = 0
for nr in range(antall):
    lengde = 1
    if forsok == 2:
        lengde = hopp
    if forsok == 3:
        lengde = rute[nr]
    felt += lengde
    flytt(-90 * felt)
    place = felt % 12
    les(-90 * felt)
robot.motor_stop(skive)
ready = 0
ferdig = 1
robot.image("tick")
robot.wait(0.2)
robot.stop("exit program")

# Egen vakt på klossen hvis en avlesning blokkerer under kjøring.
with robot.start():
    robot.wait(0.02)
    for vaktrunde in range(14000):
        stopp_tid = vakt
        if stopp_tid > 0 and robot.timer() > stopp_tid:
            robot.motor_stop(skive)
            robot.stop_others()
            feil()
        robot.wait(0.02)
    robot.motor_stop(skive)
    robot.stop_others()
    feil()
