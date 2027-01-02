# Robotens fart. Sjekk hele bevegelsen for hånd før start.
# Venstre B, høyre C, ultralyd 4. Hold minst 1,2 m fri bak bilen.
# Kjør to ganger uten å endre programmet. Tilbake stopper forsøket.
# record: 4 distance, B degrees, C degrees, 50 ms, 12 s, fase, events
# names: tur1, tur2
# project: https://aacchhee.github.io/ev3-teaching/robotens_fart.html
with robot.start():
    fase = 0
    ferdig = 0
    aktiv = 0
    puls = 0
    robot.motor_brake("BC", "brake")
    robot.motor_stop("BC")
    robot.write("Fri bane? Midt", 1)
    robot.reset_timer()
    ok = robot.button() == 0
    while ok and robot.button() == 0 and robot.timer() < 5:
        robot.wait(0.02)
    if not robot.button_is("center"):
        ok = False
    while ok and robot.button_is("center") and robot.timer() < 5:
        robot.wait(0.02)
    if not (robot.button() == 0 and robot.timer() < 5):
        ok = False
    robot.wait(0.6)
    start_mm = robot.distance(4, "mm")
    if not (start_mm >= 170 and start_mm <= 230 and robot.button() == 0):
        ok = False
    b0 = robot.degrees("B")
    c0 = robot.degrees("C")
    sist_b = 0
    sist_c = 0
    sjekk = 0
    robot.reset_timer()
    if ok:
        puls = robot.timer()
        aktiv = 1
        fase = 1
        robot.motor_start_at("BC", -14)
    while ok and robot.timer() < 3:
        robot.wait(0.01)
        b = b0 - robot.degrees("B")
        c = c0 - robot.degrees("C")
        mm = robot.distance(4, "mm")
        tid = robot.timer()
        ok = robot.button() == 0 and b >= -2 and c >= -2 and b < 1450 and c < 1450
        if not (abs(b - c) <= 30 and mm >= start_mm - 20 and mm < 1000):
            ok = False
        if b + c > 150 and mm < start_mm + 10:
            ok = False
        if tid - puls > 0.15:
            ok = False
        puls = tid
        if tid - sjekk >= 0.3:
            if not (b > sist_b + 2 and c > sist_c + 2):
                ok = False
            sist_b = b
            sist_c = c
            sjekk = tid
        if ok and tid >= 1 and tid < 2 and fase == 1:
            fase = 2
            robot.motor_start_at("BC", -32)
        if ok and tid >= 2 and tid < 3 and fase == 2:
            fase = 3
            robot.motor_start_at("BC", -14)
    robot.motor_stop("BC")
    aktiv = 0
    if not (fase == 3 and robot.timer() <= 3.1):
        ok = False
    if ok:
        fase = 4
        robot.mark(4)
    else:
        fase = 9
    robot.wait(1.4)
    if ok:
        robot.write("Ferdig", 2)
    else:
        robot.write("Sjekk. Prov igjen", 2)
    ferdig = 1

# Brems selv om en avlesning tar for lang tid.
with robot.start():
    robot.wait(0.05)
    while ferdig == 0:
        if aktiv == 1 and (robot.timer() - puls > 0.15 or robot.timer() > 3.1):
            robot.motor_stop("BC")
            robot.stop_others()
            robot.motor_stop("BC")
            fase = 9
            ok = False
            robot.wait(0.2)
            robot.write("Tidsstopp", 2)
            ferdig = 1
        robot.wait(0.02)
