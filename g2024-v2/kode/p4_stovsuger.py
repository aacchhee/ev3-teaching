#!/usr/bin/env pybricks-micropython
"""P4. Støvsugeren bruker reglene som en tabell."""
from robot import *


def hvis(p, q):
    """Implikasjonen p -> q."""
    return (not p) or q


# Styring A. s er en tilstand med seks verdier.
REGLER = [
    ("1", lambda s: hvis(s["bin_full"], not s["start_cleaning"])),
    ("2", lambda s: hvis(s["human_present"], not s["start_cleaning"])),
    ("3", lambda s: hvis(s["start_cleaning"], s["battery_ok"])),
    ("4", lambda s: hvis(s["room_dirty"] and not s["human_present"], s["start_cleaning"])),
    ("5", lambda s: hvis(s["battery_ok"] and not s["bin_full"], s["start_cleaning"])),
    ("6", lambda s: hvis(s["pet_detected"], s["human_present"])),
    ("7", lambda s: hvis(s["start_cleaning"], not s["bin_full"])),
]


def tillatte(malt, regler):
    """Listen over verdier av start_cleaning som oppfyller alle reglene."""
    svar = []
    for start in (False, True):
        s = dict(malt)
        s["start_cleaning"] = start
        # Legg start til i svar når alle reglene holder i tilstanden s.
        pass
    return svar


def main(sekunder=160, regler=REGLER):
    begynn("stovsuger")
    while tid() < sekunder:
        malt = les_tilstand()
        valg = tillatte(malt, regler)
        if not valg:
            stopp()             # et trygt valg når reglene er i konflikt
            lampe("rod")
            svar = "konflikt"
        elif valg[0]:           # bare True er mulig
            fart(5)
            lampe("gronn")
            svar = "kjor"
        else:
            stopp()
            lampe("oransje")
            svar = "vent"
        logg(*([tid()] + [int(malt[n]) for n in ("battery_ok", "bin_full",
             "human_present", "pet_detected", "room_dirty")] + [svar]))
        vent(1)
    stopp()
    lagre("stovsuger.csv", "t_s,battery_ok,bin_full,human_present,"
                           "pet_detected,room_dirty,svar")


if __name__ == "__main__":
    main()
