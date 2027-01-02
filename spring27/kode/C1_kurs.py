# IMAG2024, 2. januar 2027. Kursversjon med godkjent og lesetid etter stopp.
# Fra https://github.com/aacchhee/ev3-models/blob/61e1cef5/robots/paper-conveyor/C1.py
# SPDX-License-Identifier: GPL-3.0-only
# Transportbånd. Sjekk hele bevegelsen for hånd før start.
# Lås hodet i midten. Koble B helt fra. C mater arket.
# Bryter 1, arkdetektor 2, reflektert lys først på 3 og så på 4.
with robot.start():
    # Etter kalibrering av tillegg endrer dere bare fart. Velg 10 eller 20. Ta ett opptak om gangen.
    fart = 10
    # Mål grader per mm og kanttillegg.
    skala_c = 10.23
    tillegg = 10
    ferdig = 0
    godkjent = 0
    puls = 0
    aktiv = 0
    robot.motor_brake("C", "brake")
    robot.motor_stop("C")
    ok = robot.button() == 0 and robot.pressed(1, "released")
    if skala_c < 9 or skala_c > 12 or tillegg < 3 or tillegg > 20:
        ok = False
    if fart != 10 and fart != 20:
        ok = False
    robot.write("Klar? Midt", 1)
    start = robot.timer()
    while ok and robot.button() == 0 and robot.timer() - start < 8:
        robot.wait(0.02)
    if not robot.button_is("center"):
        ok = False
    while ok and robot.button_is("center") and robot.timer() - start < 8:
        robot.wait(0.02)
    if robot.button() != 0 or robot.timer() - start >= 8:
        ok = False
    robot.wait(0.4)

    lys = robot.reflection(3)
    if not (lys > 0 and lys < 100):
        ok = False

    lys4 = robot.reflection(4)
    if not (lys4 > 0 and lys4 < 100) or not robot.pressed(1, "released"):
        ok = False

    # Registrer forkanten én gang. Bruk første av tre nære ekko.
    c0 = robot.degrees("C")
    start = robot.timer()
    sist_tid = start
    forrige = -1
    merke = 0
    antall = 0
    trinn = 0
    maal = 0
    while ok and trinn < 3:
        ekko = robot.distance(2, "mm")
        vei = (robot.degrees("C") - c0) / skala_c
        tid = robot.timer()
        if forrige >= 0 and (tid - forrige < 0.02 or tid - forrige > 0.15):
            ok = False
        forrige = tid
        if not robot.pressed(1, "released") or not (ekko >= 20 and ekko <= 2550) or tid - start > 12 or robot.button() != 0:
            ok = False
        if vei > 80 or vei < merke - 0.5:
            ok = False
        if trinn == 0:
            if tid - start > 2 or abs(vei) > 0.5:
                ok = False
            if ekko >= 90:
                antall += 1
            else:
                antall = 0
            if ok and antall >= 5:
                trinn = 1
                antall = 0
                sist_tid = tid
                puls = tid
                aktiv = 1
                robot.motor_start_at("C", 10)
        else:
            if vei >= merke + 0.5:
                merke = vei
                sist_tid = tid
            if tid - sist_tid > 0.6:
                ok = False
            if trinn == 1:
                if ekko <= 63.5:
                    if antall == 0:
                        kant = vei
                    antall += 1
                else:
                    antall = 0
                if antall == 3:
                    maal = kant + tillegg
                    trinn = 2
                    if kant < 30 or kant > 50:
                        ok = False
            if trinn == 2:
                if ekko > 75 or vei > maal + 1:
                    ok = False
                if ok and vei >= maal:
                    trinn = 3
        puls = tid
        if ok and trinn < 3:
            robot.wait(0.05)
    robot.motor_stop("C")
    aktiv = 0
    robot.wait(0.3)
    ark = robot.degrees("C")
    if trinn != 3 or abs((ark - c0) / skala_c - maal) > 1:
        ok = False

    # Bare en person kan kontrollere de to kantene mot akselen.
    if ok:
        robot.write("50 mm? Hoyre", 2)
        start = robot.timer()
        if robot.button() != 0:
            ok = False
        while ok and robot.button() == 0 and robot.timer() - start < 10:
            robot.wait(0.02)
        if not robot.button_is("right"):
            ok = False
        while ok and robot.button_is("right") and robot.timer() - start < 10:
            robot.wait(0.02)
        if robot.button() != 0 or robot.timer() - start >= 10:
            ok = False
        ekko = robot.distance(2, "mm")
        if not (ekko >= 20 and ekko <= 75) or abs(robot.degrees("C") - ark) > 2:
            ok = False

    # Kjør sammenhengende. Kontroller innløpet før første svarte merke.
    vei = 0
    forrige = 0
    forrige_tid = robot.timer()
    vinduer = 0
    kontroll_mm = 0
    kontroll_tid = 0
    sist = 0
    start = robot.timer()
    sist_tid = start
    if not robot.pressed(1, "released"):
        ok = False
    if ok:
        puls = start
        aktiv = 1
        robot.motor_start_at("C", fart)
    while ok and vei < 180:
        robot.wait(0.01)
        vei = (robot.degrees("C") - ark) / skala_c
        ekko = robot.distance(2, "mm")
        lys = robot.reflection(3)
        lys4 = robot.reflection(4)
        tid = robot.timer()
        if robot.button() != 0 or not robot.pressed(1, "released") or not (ekko >= 20 and ekko <= 75):
            ok = False
        if (vei <= 116 and not (lys > 0 and lys < 100)) or not (lys4 > 0 and lys4 < 100):
            ok = False
        if not (vei >= forrige - 0.2 and vei - forrige <= 0.3 + 1.5 * fart * (tid - forrige_tid)):
            ok = False
        forrige = vei
        forrige_tid = tid
        if not (vei >= sist - 0.5 and vei <= 181 and vei <= 1.25 * fart * (tid - start) + 1):
            ok = False
        if tid - start > 240 / fart:
            ok = False
        # Sjekk to korte intervaller før første merke og fortsett gjennom hele turen.
        if vei >= 3 and kontroll_mm == 0:
            kontroll_mm = vei
            kontroll_tid = tid
        if kontroll_mm > 0 and vei >= kontroll_mm + 3:
            vinduer += 1
            ventet = fart * (tid - kontroll_tid)
            if vei - kontroll_mm < 0.75 * ventet or vei - kontroll_mm > 1.25 * ventet:
                ok = False
            kontroll_mm = vei
            kontroll_tid = tid
        if vei >= sist + 0.5:
            sist = vei
            sist_tid = tid
        if tid - sist_tid > 0.3:
            ok = False
        puls = tid
    robot.motor_stop("C")
    aktiv = 0
    robot.wait(0.5)
    if vinduer < 2 or robot.timer() - start < 144 / fart:
        ok = False
    if abs((robot.degrees("C") - ark) / skala_c - 180) > 2:
        ok = False
    if ok:
        godkjent = 1
        robot.write("Sjekk begge spor", 3)
    else:
        robot.write("Sjekk. Prov igjen", 3)
    ferdig = 1
    robot.wait(0.3)

# Egen vakt på klossen. Stopp også ved manglende svar i kjøreløkka.
with robot.start():
    robot.wait(0.05)
    while ferdig == 0:
        if robot.timer() > 58 or (aktiv == 1 and robot.timer() - puls > 0.18):
            robot.motor_stop("C")
            robot.stop_others()
            robot.motor_stop("C")
            ok = False
            robot.write("Tidsstopp", 4)
            ferdig = 1
        robot.wait(0.02)
