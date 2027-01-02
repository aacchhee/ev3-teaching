# Ferje. Sjekk hele bevegelsen for hånd før start.
# 0 les farge, 1 én overfart, 2 egen tom rute fra V.
# record (forsok = 2): 1 touch, 2 touch, 3 color, B degrees, C degrees, 50 ms, 510 s, feilkode, ferdig
# record: 1 touch, 2 touch, 3 color, B degrees, C degrees, 20 ms, 80 s, b, u, g, k, cargo, feilkode, ferdig, events
# names: prove1, prove2, prove3, prove4, tomtur
# project: https://aacchhee.github.io/ev3-teaching/ferje.html
forsok = 0
# Siste bekreftede plass for bonde, ulv, geit, kål. V = 0, H = 1.
b = 0
u = 0
g = 0
k = 0

# Eksempelkoder må måles på nytt. 1 foran, 2 bak, 3 farge.
ferdig = 0
vakt = 0
hjul = "BC"
mot_h = 1
# Sperret til fire forskjellige farge-ID-er er målt på den aktuelle banen.
tom = 0
ulv = 0
geit = 0
kaal = 0
cargo = 4
feilkode = 0
grense = 35


def feil(nr):
    global feilkode
    global vakt, ferdig
    robot.motor_stop(hjul)
    vakt = 0
    ferdig = -1
    feilkode = nr
    robot.led("red")
    robot.write("Sjekk. Prov igjen", 3)
    robot.write(nr, 1)
    robot.wait(0.2)
    robot.stop("exit program")


def kai(side):
    foran = robot.pressed(1, "pressed")
    bak = robot.pressed(2, "pressed")
    if foran == robot.pressed(1, "released") or bak == robot.pressed(2, "released"):
        feil(1)
    if side == 0:
        if foran or not bak:
            feil(1)
    else:
        if bak or not foran:
            feil(1)


def bekreft():
    if robot.button() != 0:
        feil(2)
    robot.led("orange")
    frist = robot.timer() + 15
    while not robot.button_is("center", "pressed"):
        if robot.timer() > frist:
            feil(2)
        robot.wait(0.02)
    while robot.button_is("center", "pressed"):
        if robot.timer() > frist:
            feil(2)
        robot.wait(0.02)


def les():
    robot.wait(0.3)
    verdi = robot.color(3)
    if not (verdi >= 0 and verdi <= 7):
        feil(3)
    for nr in range(4):
        robot.wait(0.04)
        if robot.color(3) != verdi:
            feil(3)
    return verdi


def avvis():
    global ferdig
    ferdig = 2
    robot.mark(2)
    robot.led("orange")
    robot.image("cross")
    robot.wait(0.2)
    robot.stop("exit program")


def tur(side, idnr):
    global vakt
    # Retning og grenser for en målt bane på 700 mm må prøves på riggen.
    retning = mot_h
    if side == 1:
        retning = -mot_h
    robot.reset_degrees(hjul)
    sluppet = 0
    kontakt = 0
    sakte = 0
    kant = 0
    forrige = 0
    sist_v = 0
    sist_h = 0
    kai(side)
    if robot.color(3) != idnr or robot.button() != 0 or robot.timer() > 470:
        feil(3)
    robot.led("green")
    kai(side)
    if forsok == 1:
        robot.mark(3)
    start = robot.timer()
    sist = start
    sist_mal = start
    fremgang = start
    vakt = start + 0.0105
    robot.motor_start_at(hjul, retning * 9)
    # Avgrenset løkke. CSV tar prøver uavhengig av denne.
    for nr in range(10000):
        if side == 0:
            mal = robot.pressed(1, "pressed")
        else:
            mal = robot.pressed(2, "pressed")
        if (side == 0 and mal == robot.pressed(1, "released")) or (side == 1 and mal == robot.pressed(2, "released")):
            # Bryteren kan skifte mellom de to avlesningene.
            if side == 0:
                mal = robot.pressed(1, "pressed")
                if mal == robot.pressed(1, "released"):
                    feil(7)
            else:
                mal = robot.pressed(2, "pressed")
                if mal == robot.pressed(2, "released"):
                    feil(7)
        if mal and kontakt == 0:
            robot.motor_stop(hjul)
            vakt = 0
            kant = robot.timer()
            kontakt = 1
        lest = robot.timer()
        if side == 0:
            fra = robot.pressed(2, "pressed")
        else:
            fra = robot.pressed(1, "pressed")
        tid = robot.timer()
        if (side == 0 and fra == robot.pressed(2, "released")) or (side == 1 and fra == robot.pressed(1, "released")):
            if side == 0:
                fra = robot.pressed(2, "pressed")
                if fra == robot.pressed(2, "released"):
                    feil(6)
            else:
                fra = robot.pressed(1, "pressed")
                if fra == robot.pressed(1, "released"):
                    feil(6)
        # Klokka teller hele ms. Avvis fra 11 ms, også ved avrunding.
        if tid - sist > 0.0105 or lest - sist_mal > 0.0105:
            feil(4)
        sist_mal = lest
        sist = tid
        if kontakt == 0:
            vakt = lest + 0.0105
        if tid - start >= grense:
            robot.motor_stop(hjul)
            vakt = 0
            if forsok == 1:
                robot.mark(5)
            feil(5)
        if sluppet == 0:
            if mal or tid - start >= 1:
                feil(6)
            if not fra:
                sluppet = 1
        elif fra:
            feil(6)
        if kontakt == 1 and not mal:
            feil(7)
        if robot.button() != 0 or robot.color(3) != idnr:
            feil(3)
        venstre = retning * robot.degrees("B")
        hoyre = retning * robot.degrees("C")
        if not (venstre >= 0 and hoyre >= 0 and venstre <= 1470 and hoyre <= 1470 and abs(venstre - hoyre) <= 12):
            feil(8)
        if venstre < sist_v - 1 or hoyre < sist_h - 1:
            feil(8)
        sist_v = venstre
        sist_h = hoyre
        minste = min(venstre, hoyre)
        if kontakt == 1:
            if minste < 1370 or sakte == 0:
                feil(7)
            if lest - kant >= 0.031:
                if robot.timer() - start >= grense:
                    if forsok == 1:
                        robot.mark(5)
                    feil(5)
                if forsok == 1:
                    robot.mark(4)
                return 1
        else:
            if minste > forrige:
                fremgang = tid
                forrige = minste
            if tid - fremgang > 0.35 or minste < forrige - 1:
                feil(8)
            if sakte == 0 and minste >= 1150:
                robot.motor_start_at(hjul, retning * 2)
                sakte = 1
        robot.wait(0.004)
    feil(4)
    return 0


robot.reset_timer()
robot.motor_brake(hjul, "brake")
if forsok == 0:
    bekreft()
    robot.write(les(), 1)
    ferdig = 1
    robot.wait(1)
    robot.stop("exit program")
if forsok != 1 and forsok != 2:
    feil(9)
if mot_h != 1 and mot_h != -1:
    feil(9)
if grense <= 0 or grense > 35:
    feil(9)
if (b != 0 and b != 1) or (u != 0 and u != 1) or (g != 0 and g != 1) or (k != 0 and k != 1):
    feil(9)
koder = [tom, ulv, geit, kaal]
for i in range(4):
    verdi = koder[i]
    if verdi < 1 or verdi > 7 or int(verdi) != verdi:
        feil(9)
if tom == ulv or tom == geit or tom == kaal or ulv == geit or ulv == kaal or geit == kaal:
    feil(9)
antall = 1
if forsok == 2:
    # Start før første kontakt, før ferja for hånd til V uten drift.
    if b != 0 or not robot.pressed(1, "released") or not robot.pressed(2, "released") or robot.color(3) != tom:
        feil(1)
    antall = 12
    robot.wait(0.3)
else:
    kai(b)
    if g != b and (g == u or g == k):
        feil(9)
bekreft()
for etappe in range(antall):
    kai(b)
    idnr = les()
    kai(b)
    cargo = 4
    for j in range(4):
        if koder[j] == idnr:
            cargo = j
    if forsok == 1:
        robot.mark(1)
        if cargo == 4:
            avvis()
        if (cargo == 1 and u != b) or (cargo == 2 and g != b) or (cargo == 3 and k != b):
            avvis()
        # Bare en sikkerhetssjekk av den valgte turen.
        if cargo != 2 and g == b:
            if (cargo != 1 and u == b) or (cargo != 3 and k == b):
                avvis()
    elif cargo != 0:
        feil(3)
    if tur(b, idnr) != 1:
        feil(7)
    b = 1 - b
    if cargo == 1:
        u = b
    if cargo == 2:
        g = b
    if cargo == 3:
        k = b
    robot.motor_stop(hjul)
    robot.wait(0.25)
    kai(b)
    if forsok == 1:
        # Loss ved stillstand. Nytt trykk bekrefter tom bunn.
        bekreft()
        if les() != tom:
            feil(3)
        kai(b)
    else:
        for pause in range(64):
            kai(b)
            if robot.color(3) != tom or robot.button() != 0:
                feil(3)
            robot.wait(0.02)
ferdig = 1
robot.image("tick")
robot.wait(0.2)
robot.stop("exit program")

# Egen vakt på klossen hvis en avlesning blokkerer under kjøring.
with robot.start():
    robot.wait(0.02)
    for vaktrunde in range(100000):
        stopp_tid = vakt
        if stopp_tid > 0 and robot.timer() > stopp_tid:
            robot.motor_stop(hjul)
            robot.stop_others()
            feil(4)
        robot.wait(0.006)
    robot.motor_stop(hjul)
    robot.stop_others()
    feil(4)
