# Bilderekonstruksjon. Sjekk hele bevegelsen for hånd før start.
# Vogn B, mating C, nullbryter 1, arkdetektor 2, lys 3. Ta av vognlåsene.
# Midt starter. Høyre bekrefter begge 50 mm-merker. Tilbake avbryter.
# record: 3 reflection, B degrees, C degrees, 25 ms, 300 s, row, col, ready
# names: ark1, ark2
# project: https://aacchhee.github.io/ev3-teaching/bilderekonstruksjon.html
with robot.start():
    # Mål grader per mm, retning, kanttillegg og avstand fra bryter.
    skala_b = 10.23
    skala_c = 10.23
    tillegg = 10
    fra_bryter = 2.4
    lystall = 0
    ready = 0
    row = 0
    col = 0
    ferdig = 0
    puls = 0
    aktiv = 0
    robot.motor_brake("BC", "brake")
    robot.motor_stop("BC")
    ok = robot.button() == 0 and robot.pressed(1, "released")
    if skala_c < 9 or skala_c > 12 or tillegg < 3 or tillegg > 20:
        ok = False
    if skala_b < 9 or skala_b > 12 or fra_bryter < 2 or fra_bryter > 4:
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

    # Søk, slipp bryteren, gå 3 mm til og søk på nytt.
    for tur in range(3):
        if ok:
            retur = tur == 1
            if robot.pressed(1) != retur or robot.button() != 0:
                ok = False
        if ok:
            start = robot.timer()
            b0 = robot.degrees("B")
            # Kort søk fra målt start. Større grense bare bort fra bryteren.
            grense = 4.3
            fart = -4
            if retur:
                grense = 6
                fart = 5
            if tur == 2:
                grense = 3.6
                fart = -3
            slipp = -1
            treff = False
            sist = 0
            sist_tid = start
            puls = robot.timer()
            aktiv = 1
            robot.motor_start_at("B", fart)
            while ok and not treff:
                robot.wait(0.01)
                trykk = robot.pressed(1)
                if trykk == robot.pressed(1, "released"):
                    trykk = robot.pressed(1)
                    if trykk == robot.pressed(1, "released"):
                        ok = False
                vei = (b0 - robot.degrees("B")) / skala_b
                if retur:
                    vei = -vei
                    if not trykk and slipp < 0:
                        slipp = vei
                    if trykk and slipp >= 0:
                        ok = False
                    treff = slipp >= 0 and vei >= slipp + 3
                else:
                    treff = trykk
                    if treff and vei < 2:
                        ok = False
                tid = robot.timer()
                if vei >= sist + 0.2:
                    sist = vei
                    sist_tid = tid
                if vei < -0.2 or vei > grense or tid - start > 2.5 or tid - sist_tid > 0.3:
                    ok = False
                if robot.button() != 0:
                    ok = False
                puls = tid
            robot.motor_stop("B")
            aktiv = 0
            robot.wait(0.2)
            if robot.pressed(1) == retur or abs(robot.degrees("B") - b0) > (grense + 0.2) * skala_b:
                ok = False
    hjem = robot.degrees("B")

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
        if not robot.pressed(1) or not (ekko >= 20 and ekko <= 2550) or tid - start > 12 or robot.button() != 0:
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

    # Ett nytt mål om gangen. Bruk absolutte mål for å unngå summerte feil.
    nr = 0
    while ok and nr < 121:
        row = int(nr / 11)
        col = nr - row * 11
        if row % 2 == 1:
            col = 10 - col
        mating = row > 0 and nr % 11 == 0
        bmaal = hjem + (fra_bryter + col * 10) * skala_b
        cmaal = ark + row * 10 * skala_c
        b = robot.degrees("B")
        c = robot.degrees("C")
        feil = bmaal - b
        if mating:
            feil = cmaal - c
        retning = 1
        if feil < 0:
            retning = -1
        if abs(feil) > 130 or abs(feil) < 10 or (mating and retning < 0):
            ok = False
        if robot.button() != 0 or (nr > 0 and not robot.pressed(1, "released")):
            ok = False
        start = robot.timer()
        sist_tid = start
        sist = abs(feil)
        if ok:
            puls = start
            aktiv = 1
            if mating:
                robot.motor_start_at("C", 16)
            else:
                robot.motor_start_at("B", 16 * retning)
        while ok and retning * feil > 1:
            robot.wait(0.01)
            b = robot.degrees("B")
            c = robot.degrees("C")
            feil = bmaal - b
            if mating:
                feil = cmaal - c
            tid = robot.timer()
            if retning * feil < sist - 2:
                sist = retning * feil
                sist_tid = tid
            if tid - start > 1.5 or tid - sist_tid > 0.25 or retning * feil > sist + 2:
                ok = False
            if b < hjem - 2 or b > hjem + (fra_bryter + 100.5) * skala_b:
                ok = False
            if c < ark - 2 or c > ark + 100.5 * skala_c or robot.button() != 0:
                ok = False
            if not robot.pressed(1, "released") and (nr > 0 or b - hjem > 2 * skala_b):
                ok = False
            puls = tid
        robot.motor_stop("BC")
        aktiv = 0
        robot.wait(0.2)
        b = robot.degrees("B")
        c = robot.degrees("C")
        ekko = robot.distance(2, "mm")
        if abs(b - bmaal) > 5 or abs(c - cmaal) > 5 or not robot.pressed(1, "released"):
            ok = False
        if not (ekko >= 20 and ekko <= 75) or robot.button() != 0:
            ok = False
        if ok:
            # Kontroller ro før vi åpner målevinduet.
            robot.wait(0.05)
            if robot.degrees("B") != b or robot.degrees("C") != c:
                ok = False
        if ok:
            lav = 100
            hoy = 0
            ready = 1
            for sjekk in range(5):
                robot.wait(0.05)
                lys = robot.reflection(3)
                if not (lys > 0 and lys < 100) or robot.button() != 0:
                    ok = False
                if lys < lav:
                    lav = lys
                if lys > hoy:
                    hoy = lys
                if hoy - lav > 4:
                    ok = False
                if ok:
                    lystall += 1
            ready = 0
            if abs(robot.degrees("B") - b) > 1 or abs(robot.degrees("C") - c) > 1:
                ok = False
        nr += 1
    robot.motor_stop("BC")
    if ok and nr == 121 and lystall == 605:
        ready = 2
        robot.write("Sjekk 121 i CSV", 3)
    else:
        robot.write("Sjekk. Prov igjen", 3)
    robot.wait(0.3)
    ferdig = 1

# Egen vakt på klossen. Stopp også ved manglende svar i kjøreløkka.
with robot.start():
    robot.wait(0.05)
    while ferdig == 0:
        if robot.timer() > 285 or (aktiv == 1 and robot.timer() - puls > 0.18):
            robot.motor_stop("BC")
            robot.stop_others()
            robot.motor_stop("BC")
            ok = False
            robot.write("Tidsstopp", 4)
            ferdig = 1
        robot.wait(0.02)
