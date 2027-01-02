# Merker og smuss. Sjekk hele bevegelsen for hånd før start.
# Venstre B, høyre C, reflektert lys ned på 3. Én stripe per tur.
# record: 3 reflection, B degrees, C degrees, 25 ms, 25 s
# names: ren, smuss, ny_ren, ny_smuss
# project: https://aacchhee.github.io/ev3-teaching/merker_og_smuss.html
with robot.start():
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
    lys = robot.reflection(3)
    if robot.button() != 0 or not (lys >= 40 and lys <= 100):
        ok = False
    b0 = robot.degrees("B")
    c0 = robot.degrees("C")
    sist_b = 0
    sist_c = 0
    sjekk = 0
    robot.reset_timer()
    b = 0
    c = 0
    if ok:
        puls = robot.timer()
        aktiv = 1
        robot.motor_start_at("BC", 5)
    while ok and robot.timer() < 16 and b + c < 1160:
        robot.wait(0.01)
        b = robot.degrees("B") - b0
        c = robot.degrees("C") - c0
        lys = robot.reflection(3)
        tid = robot.timer()
        ok = robot.button() == 0 and b >= -2 and c >= -2 and b < 600 and c < 600
        if abs(b - c) > 12 or not (lys >= 0 and lys <= 100):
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
    robot.motor_stop("BC")
    aktiv = 0
    lys = robot.reflection(3)
    if b + c < 1160 or robot.timer() >= 16 or not (lys >= 40 and lys <= 100):
        ok = False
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
        if aktiv == 1 and (robot.timer() - puls > 0.15 or robot.timer() > 16):
            robot.motor_stop("BC")
            robot.stop_others()
            robot.motor_stop("BC")
            ok = False
            robot.write("Tidsstopp", 2)
            ferdig = 1
        robot.wait(0.02)
