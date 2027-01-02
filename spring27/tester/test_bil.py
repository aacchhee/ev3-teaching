"""Kjør med python -m unittest discover -s tester fra spring27."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROT = Path(__file__).resolve().parents[1]
VERKTOY = ROT / "verktoy"
sys.path[:0] = [str(ROT), str(VERKTOY)]
from opptak import bil, hent


def start(navn, kilde="raa", **valg):
    """Kjør et ukeprogram med andre innstillinger. Argumenter som ikke står i koden, legges i siste kall."""
    tekst = (ROT / "uker" / f"{navn}.py").read_text(encoding="utf-8").replace("from maalinger import maalinger\n", "")
    for felt, verdi in valg.items():
        tekst, antall = re.subn("^" + felt + " = .*", lambda m: f"{felt} = {verdi!r}",
                                tekst, count=1, flags=re.M)
        if antall == 0:
            assert kilde == "egen" and tekst.rstrip().endswith(")"), felt
            tekst = tekst.rstrip()[:-1] + f", {felt}={verdi!r})"
    ns = {"maalinger": kilde}
    try:
        with redirect_stdout(StringIO()) as logg:
            exec(tekst, ns)
        return ns.get("resultat", ns), logg.getvalue()
    finally:
        plt.close("all")


class Biltest(unittest.TestCase):
    def test_samme_turer(self):
        for kontroll in (False, True):
            for steg in (0, 3, 16, 32):
                a, logg = start("robotens_fart/uke6", kontroll=kontroll, steg=steg)
                b, _ = start("robotens_fart/uke6", kontroll=kontroll, steg=steg, kilde="sim")
                self.assertNotIn("sim_robotens_fart_1" if kontroll else "sim_robotens_fart_2", logg)
                for key in ("t", "s", "sh", "u", "midt", "v", "vh", "feil"):
                    np.testing.assert_allclose(a[key], b[key], rtol=0, atol=1e-9)

    def test_egen(self):
        with TemporaryDirectory(prefix="to turer ") as tmp:
            fil = Path(tmp) / "én tur.csv"
            fil.write_bytes((VERKTOY / "raadata/sim_robotens_fart_1.csv").read_bytes())
            with self.assertRaisesRegex(ValueError, "omkrets"):
                start("robotens_fart/uke4", kilde="egen", tur1=str(fil))
            _, logg = start("robotens_fart/uke4", kilde="egen", tur1=str(fil), omkrets_mm=176)
            self.assertIn(fil.name, logg)
            self.assertNotIn("SIMULERT", logg)
            with self.assertRaisesRegex(ValueError, "retning"):
                start("robotens_fart/uke4", kilde="egen", tur1=str(fil), omkrets_mm=176, fortegn=(1,-1))
            for tekst in ("elapsed_ms,x\n0,1\n", "elapsed_ms,B_deg\n0,1\n10,2,3\n"):
                fil.write_text(tekst)
                with self.assertRaises(ValueError):
                    start("robotens_fart/uke4", kilde="egen", tur1=str(fil), omkrets_mm=176)

    def test_tidsrom(self):
        def les():
            return hent("egen", "", ROT / "maalinger/simulert-tur.csv")
        with redirect_stdout(StringIO()):
            for del_s in (None, (0, 0.45), (0.45, 0.85)):
                with self.assertRaisesRegex(ValueError, "sammenhengende"):
                    bil(les(), 176, del_s=del_s)
            self.assertEqual(len(bil(les(), 176, del_s=(0, 0.35))["tid_s"]), 8)
