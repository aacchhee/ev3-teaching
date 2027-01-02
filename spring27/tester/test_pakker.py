"""Pakk ut hvert prosjekt som en student og kjør alt, først med eksemplene og så med egne opptak."""
from concurrent.futures import ThreadPoolExecutor
import csv
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from test_bil import ROT, VERKTOY, unittest
from test_dreiefot import lysfil, skivefil
from test_ferje_bolge import AVVIST, TUR, tomtur
from test_skanner import lagre, skanning
from test_transport import opptak

sys.path.insert(0, str(ROT / "nett"))
import pakker

PROSJEKTER = sorted(mappe.name for mappe in (ROT / "uker").iterdir())
KJOR = """
import json, pathlib, runpy, sys
import matplotlib
matplotlib.use("Agg")
sys.path.insert(0, "")
for fil in sorted(pathlib.Path().glob("uke*.py")):
    runpy.run_path(str(fil), run_name="__main__")
if "--notatbok" in sys.argv:
    bok = json.loads(next(pathlib.Path().glob("*.ipynb")).read_text(encoding="utf-8"))
    navn = {}
    for celle in bok["cells"]:
        if celle["cell_type"] == "code":
            exec("".join(celle["source"]), navn)
"""


def raa(navn):
    return (VERKTOY / f"raadata/sim_{navn}.csv").read_text(encoding="utf-8")


def med_felt(tekst, **felt):
    """Legg til variabler slik robotprogrammet gjør, med tomme felt i første rad."""
    hode, forste, *rader = tekst.strip().split("\n")
    verdier = "".join(f",{v}" for v in felt.values())
    return "\n".join([hode + "".join(f",v_{k}" for k in felt), forste + "," * len(felt), *(r + verdier for r in rader)])


def egne_opptak(navn, mappe):
    """Opptak med samme navn og kolonner som robotprogrammene gir, og målene som hører til."""
    def skriv(**filer):
        for fil, tekst in filer.items():
            (mappe / f"{fil}.csv").write_text(tekst, encoding="utf-8")

    if navn == "kjorelengde":
        baand = {}
        for notat in ("notat", "notat_kontroll"):
            with (VERKTOY / f"sim_kjorelengde_{notat}.csv").open(encoding="utf-8") as f:
                for nr, rad in enumerate(csv.DictReader(f, delimiter=";"), 1):
                    fil = rad["forsok"] if notat == "notat" else f"ny{nr}"
                    baand[fil] = float(rad["baand_mm"])
                    skriv(**{fil: med_felt(raa("kjorelengde_" + rad["forsok"]),
                                           power_pct=rad["paadrag_pct"], duration_s=rad["varighet_s"])})
        return dict(omkrets_mm=176, baand_mm=baand)
    if navn == "fjellkartlegging":
        lagre(mappe / "kart.csv", skanning((24, 512)))
        return dict(graatrapp=[6, 24, 43, 61, 80])
    if navn == "bilderekonstruksjon":
        for nr, null in enumerate([(24, 512), (27, 1535)], 1):
            lagre(mappe / f"ark{nr}.csv", skanning(null, nr))
        return {}
    if navn == "lysfolger":
        sving = range(-60, 61, 15)
        skriv(ut=lysfil(25, 78, [(a, 0) for a in sving]), tilbake=lysfil(30, 76, [(a, 0) for a in sving[::-1]]),
              nett=lysfil(25, 78, [(a * (-1)**j, (j-3)*40/3) for j in range(7) for a in sving]),
              steg=med_felt(lysfil(34, 80, [(0, 0), (15, 0)]), a0=0, b0=0, a1=15, b1=0))
        return {}
    if navn == "merker_og_smuss":
        skriv(**{ny + spor: raa(f"merker_og_smuss_{kontroll}{spor}") for ny, kontroll in (("", ""), ("ny_", "kontroll_"))
                 for spor in ("ren", "smuss")})
        return dict(omkrets_mm=180, start_mm=0)
    if navn == "robotens_fart":
        skriv(tur1=raa("robotens_fart_1"), tur2=raa("robotens_fart_2"))
        return dict(omkrets_mm=176)
    if navn == "transportband":
        skriv(A=opptak(10), B=opptak(20))
        return dict(avstand_mm=72, sensor3=[10, 80], sensor4=[10, 80])
    if navn == "bolger":
        return dict(bilder_s=120, skala=1000, lengde_m=2.4, utreise=[(19, 450, 8), (31, 1050, 8)],
                    retur=[(85, 1050, -7)], knuteskala=1000, knuter_px=[1200, 2400], telling=[36, 498, 120, 10])
    if navn == "sorteringskarusell":
        skriv(runde1=med_felt(skivefil(range(13), -90), fortegn=-1),
              runde2=med_felt(skivefil(range(13), -90, 5), fortegn=-1),
              rute=med_felt(skivefil([0, 5, 7], 90), fortegn=1))
        return dict(farger={2: "bla", 5: "rod", 6: "tom"}, rute=[0, 5, 7])
    skriv(prove1=AVVIST, prove2=TUR, tomtur="\n".join(tomtur()))
    return dict(farger={6: "tom", 5: "ulv", 4: "geit", 2: "kaal"}, uke10=["prove1"], uke11=["prove2"])


class Pakker(unittest.TestCase):
    def kjor(self, navn, egne):
        with TemporaryDirectory(prefix="mitt prosjekt ") as tmp:
            rot = Path(tmp) / navn
            for sti, fil in pakker.innhold(navn).items():
                maal = rot / sti
                maal.parent.mkdir(parents=True, exist_ok=True)
                maal.write_bytes(fil.encode() if isinstance(fil, str) else fil.read_bytes())
            if egne:
                (rot / "opptak").mkdir(exist_ok=True)
                fil = rot / "maalinger.py"
                fil.write_text(f"maalinger = {dict(egne=True, **egne_opptak(navn, rot / 'opptak'))!r}\n", encoding="utf-8")
                for uke in rot.glob("uke*.py"):
                    uke.write_text(re.sub(r"^kontroll = False", "kontroll = True", uke.read_text(encoding="utf-8"),
                                          flags=re.M), encoding="utf-8")
            miljo = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"} | dict(PYTHONIOENCODING="utf-8")
            svar = subprocess.run([sys.executable, "-c", KJOR, *([] if egne else ["--notatbok"])], cwd=rot, env=miljo,
                                  capture_output=True, text=True, encoding="utf-8")
            return navn, svar.returncode, svar.stdout, svar.stderr

    def alle(self, egne):
        with ThreadPoolExecutor(4) as arbeidere:
            yield from arbeidere.map(lambda navn: self.kjor(navn, egne), PROSJEKTER)

    def test_eksempler(self):
        for navn, kode, _, feil in self.alle(False):
            with self.subTest(navn):
                self.assertEqual(kode, 0, feil)

    def test_egne_opptak(self):
        for navn, kode, ut, feil in self.alle(True):
            with self.subTest(navn):
                self.assertEqual(kode, 0, feil)
                self.assertNotIn("SIMULERT", ut)

    def test_tekst_i_notatboka(self):
        for navn in PROSJEKTER:
            bok = pakker.notatbok(navn)
            with self.subTest(navn):
                self.assertNotRegex(bok, r":::|\{\.|\{#|Send til prosjektet|nettleseren|\]\((?!https:)[^)]*\.md")
                self.assertEqual(bok.count("Lagre CSV"), (ROT / "robot" / f"{navn}.py").is_file())

    def test_robotprogram(self):
        kart, bilde = [(ROT / f"robot/{navn}.py").read_text(encoding="utf-8").split("with robot.start():")[1]
                       for navn in ("fjellkartlegging", "bilderekonstruksjon")]
        self.assertEqual(kart, bilde)
        for navn in PROSJEKTER:
            fil = ROT / f"robot/{navn}.py"
            if fil.is_file():
                with self.subTest(navn):
                    topp = fil.read_text(encoding="utf-8").split("# project: ")
                    self.assertIn("# record: ", topp[0])
                    self.assertTrue(topp[1].startswith(f"https://aacchhee.github.io/ev3-teaching/{navn}.html\n"))
