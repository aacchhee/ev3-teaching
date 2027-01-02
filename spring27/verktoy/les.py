"""Les eksempeltabellene og velg mellom eksempel og egne målinger."""
import csv
from functools import wraps
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def med_maalinger(oversett):
    """Ta imot «maalinger» fra oppgaven og velg mellom eksempelet og egne opptak."""
    def pynt(vis):
        @wraps(vis)
        def start(kilde, *valg, **andre):
            if isinstance(kilde, str):  # Brukt i testene.
                return vis(kilde, *valg, **andre)
            if not kilde:
                raise ValueError("Kjør cellen under «Egne målinger» først.")
            plt.close("all")
            egne = dict(kilde)
            if not egne.pop("egne"):
                return vis("raa", *valg, **andre)
            return vis("egen", *valg, **oversett(**egne), **andre)
        return start
    return pynt


def les(kilde, navn):
    if kilde not in ("sim", "egen"):
        raise ValueError("Velg sim eller egen")
    mappe = Path(__file__).parent
    fil = mappe / (kilde + "_" + navn + ".csv")
    if not fil.is_file():
        raise FileNotFoundError(f"Finner ikke {fil.name}. Sjekk kilde og mappe {mappe}.")
    print("SIMULERTE DATA" if kilde == "sim" else "EGNE MÅLINGER", fil.name)
    with fil.open(encoding="utf-8-sig", newline="") as f:
        tabell = csv.DictReader(f, delimiter=";")
        rader = list(tabell)
    if not rader or not {"kilde", "forsok", "tid_s"} <= set(tabell.fieldnames):
        raise ValueError("Sjekk overskrift og semikolon i " + fil.name)
    if len(set(tabell.fieldnames)) != len(tabell.fieldnames):
        raise ValueError("To kolonner har samme navn i " + fil.name)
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
            try:
                tall = np.array([x.replace(",", ".") for x in felt], dtype=float)
            except ValueError as feil:
                raise ValueError(f"Sjekk tallene i {navn} i {fil.name}.") from feil
            if not np.isfinite(tall).all():
                raise ValueError("Manglende måling i " + navn + ". Sjekk råfila.")
            data[navn] = tall
    return data


def ruter(data, forsok):
    """Plasser ett skannet ark i en tabell. Ubrukte ruter står tomme."""
    velg = data["forsok"] == forsok
    if not velg.any():
        raise ValueError("Mangler forsøk " + forsok)
    i = data["kolonne"][velg]
    j = data["rad"][velg]
    for akse in (i, j):
        if not np.isin(akse, np.arange(11)).all():
            raise ValueError("Rad og kolonne skal være heltall fra 0 til 10.")
    if len(set(zip(i, j))) != len(i):
        raise ValueError("Samme punkt er registrert to ganger i " + forsok)
    ark = np.full((11, 11), np.nan)
    ark[j.astype(int), i.astype(int)] = data["lys_pct"][velg]
    return ark


def vis(kilde, forsok):
    """Ta med datakilden også når figuren lagres uten terminalutskriften."""
    if not isinstance(kilde, str):
        kilde = "egen" if kilde["egne"] else "raa"
    navn = {"raa": "Simulert opptak", "egen": "Egen måling", "sim": "Simulert tabell"}
    for nr in plt.get_fignums():
        figur = plt.figure(nr)
        figur.text(0.99, 0.99, f"{navn[kilde]} · {forsok}", ha="right", va="top",
                   fontsize=8, color="0.25", bbox=dict(facecolor="white", edgecolor="none", pad=1))
    plt.show()
