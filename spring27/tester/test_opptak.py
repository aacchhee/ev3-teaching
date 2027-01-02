"""Kontroller feil og valg før resultatene vises."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from test_bil import VERKTOY, np, start, unittest
from opptak import hent, les_opptak
from stopp import skann


class Opptak(unittest.TestCase):
    def test_ukjent_tilstand(self):
        with redirect_stdout(StringIO()):
            d = hent("raa", "fjellkartlegging_ark1", "")
            d["v_col"] = (d["B_deg"] - 25) / 32
            d["v_row"] = (d["C_deg"] - 80) / -21
            d["v_ready"] = np.ones(len(d["B_deg"]))
            d["v_ready"][0] = np.nan
            with patch("stopp.hent", return_value=d):
                a = skann("raa", "fjellkartlegging", "ark1", "", None, None, False)
                self.assertEqual(np.isfinite(a).sum(), 118)
                d["v_row"][-1] = np.nan
                with self.assertRaisesRegex(ValueError, "v_row"):
                    skann("raa", "fjellkartlegging", "ark1", "", None, None, False)
                d["v_ready"][-3:] = 0
                with self.assertRaisesRegex(ValueError, "121"):
                    skann("raa", "fjellkartlegging", "ark1", "", None, None, False)

    def test_ingen_automatisk_reserve(self):
        for navn in ("sorteringskarusell/uke14", "fjellkartlegging/uke1", "bilderekonstruksjon/uke4", "kjorelengde/uke1", "merker_og_smuss/uke4", "lysfolger/uke1", "transportband/uke7", "bolger/uke7", "sorteringskarusell/uke10", "ferje/uke10"):
            with self.subTest(navn=navn), self.assertRaises((FileNotFoundError, ValueError)):
                start(navn, kilde="egen")
            start(navn, kilde="sim")

    def test_ujevne_tider(self):
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "tur.csv"
            fil.write_text("elapsed_ms,B_deg,C_deg,p4_range_mm\n" +
                           "".join(f"{t},{95-i*2},{72-i*2},{300+i}\n"
                                   for i, t in zip([0,0,0,1,2,2,2], [0, 48, 101, 148, 200, 251, 302])))
            a, _ = start("robotens_fart/uke4", kilde="egen", tur1=str(fil), omkrets_mm=180)
            np.testing.assert_allclose(a["sh"], a["s"] - 300)
            np.testing.assert_allclose(a["midt"], np.arange(6)*0.05 + 0.025)
            self.assertNotAlmostEqual(a["s"][3], 301)

    def test_sensorfil(self):
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "test.csv"
            for innhold in ["elapsed_ms,x\n0.5,1", "elapsed_ms,x\n0,1\n0,1",
                            "elapsed_ms,x\n0,nan", "elapsed_ms,x,x\n0,1,2"]:
                fil.write_text(innhold)
                with self.assertRaises(ValueError):
                    les_opptak(fil)
