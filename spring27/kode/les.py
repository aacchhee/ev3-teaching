"""Les prosjektfiler i arbeidsmappen. Virker også i Matematikkverksted."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def les(kilde, navn):
    if kilde not in ("sim", "egen"):
        raise ValueError("Velg sim eller egen")
    fil = Path(kilde + "_" + navn + ".csv")
    print("SIMULERTE DATA" if kilde == "sim" else "EGNE MÅLINGER", fil)
    with fil.open(encoding="utf-8-sig", newline="") as f:
        tabell = csv.DictReader(f, delimiter=";")
        rader = list(tabell)
    if not rader or not {"kilde", "forsok", "tid_s"} <= set(tabell.fieldnames):
        raise ValueError("Sjekk overskrift og semikolon i " + fil.name)
    for rad in rader:
        if None in rad or rad["kilde"] != kilde or not rad["forsok"]:
            raise ValueError("Sjekk kilde, forsøk og kolonner i " + fil.name)
    data = {}
    for navn in tabell.fieldnames:
        felt = [rad[navn] for rad in rader]
        if None in felt or "" in felt:
            raise ValueError("Tomt felt i " + navn)
        if navn in ("kilde", "forsok", "farge", "last", "kai", "tilstand", "hendelse"):
            data[navn] = np.array(felt)
        else:
            tall = np.array([x.replace(",", ".") for x in felt], dtype=float)
            if not np.isfinite(tall).all():
                raise ValueError("Manglende måling i " + navn + ". Sjekk råfila.")
            data[navn] = tall
    return data
