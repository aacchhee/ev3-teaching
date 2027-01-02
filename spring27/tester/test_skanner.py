"""Opptak med A1_B2.py og eldre manuelle målinger."""
import csv
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import VERKTOY, np, start, unittest
from terreng import les_kart


def skanning(null, tillegg=0):
    rader = [
        ["elapsed_ms", "p3_light_pct", "B_deg", "C_deg", "v_row", "v_col", "v_ready"],
        [0, 60, null[0]+16, null[1]-512, "", "", ""],
    ]
    for rad in range(11):
        for kol in range(11)[::(-1)**rad]:
            b = null[0] + round(102.3 * kol)
            c = null[1] + round(102.3 * rad)
            lys = 15 + 2*kol + 3*rad + tillegg
            for klar in (0, 1, 1, 1, 1, 1, 1):
                rader.append([25*(len(rader)-1), lys, b, c, rad, kol, klar])
    for _ in range(2):
        rader.append([25*(len(rader)-1), lys, b, c, rad, kol, 2])
    return rader


def lagre(fil, rader):
    with fil.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rader)


class Skanner(unittest.TestCase):
    def setUp(self):
        mappe = Path(self.enterContext(TemporaryDirectory()))
        self.filer = {"ark1": mappe / "første.csv", "ark2": mappe / "andre.csv"}
        self.null = {"ark1": (24, 512), "ark2": (27, 1535)}
        self.enterContext(redirect_stdout(StringIO()))

    def kart(self, rader, kontroll=False):
        fil = self.filer["ark1"]
        lagre(fil, rader)
        return les_kart("egen", fil=fil, null=self.null["ark1"], trinn=(102.3, 102.3),
                        graatrapp=[6, 24, 43, 61, 80], kontroll=kontroll)

    def test_automatisk_null_uten_maalevinduer(self):
        fil = self.filer["ark1"]
        lagre(fil, [rad for rad in skanning(self.null["ark1"]) if rad[-1] != 1])
        with self.assertRaisesRegex(ValueError, "0 målevinduer"):
            les_kart("egen", fil=fil, graatrapp=[6, 24, 43, 61, 80])

    def test_kart(self):
        rader = skanning(self.null["ark1"])
        # En grads forskyvning gir fortsatt bare ett målepunkt i dette vinduet.
        for rad in rader[3:6]:
            rad[2] += 1
        kart = self.kart(rader)
        kontroll = self.kart(rader, kontroll=True)
        self.assertEqual(np.isfinite(kart).sum(), 118)
        np.testing.assert_equal(np.isnan(kart), np.isfinite(kontroll))
        self.assertAlmostEqual(kontroll[7, 3], 100 + 1800/19)

    def test_to_skanninger(self):
        for i, navn in enumerate(self.filer):
            lagre(self.filer[navn], skanning(self.null[navn], i))
        valg = dict(kilde="egen", null=self.null, trinn=(102.3, 102.3),
                    filer={k: str(f) for k, f in self.filer.items()})
        for i, navn in enumerate(self.filer):
            for venstre in (0, 6):
                a, logg = start("bilderekonstruksjon/uke6", **valg, forsok=navn, venstre=venstre, kontroll=True)
                self.assertIn("Arbeid 103 Kontroll 18", logg)
                self.assertEqual(a["original"][1, 1], 15 + 2*(venstre+1) + 3*4 + i)
        self.filer["ark2"].write_bytes(self.filer["ark1"].read_bytes())
        with self.assertRaises(ValueError):
            start("bilderekonstruksjon/uke4", **valg)

    def test_ufullstendig_eller_ustabilt(self):
        rader = skanning(self.null["ark1"])
        for feil in ([rader[0], *rader[2:]], rader[:-1], [rad[:4]+rad[6:] for rad in rader],
                     rader[:3]+rader[9:]):
            with self.assertRaises(ValueError):
                self.kart(feil)
        for i, felt, verdi in [(2, 6, 9), (3, 5, 4), (4, 2, 99), (8, 1, 80), (-1, 4, 1)]:
            feil = skanning(self.null["ark1"])
            feil[i][felt] = verdi
            with self.subTest(i=i, felt=felt), self.assertRaises(ValueError):
                self.kart(feil)

    def test_mangler_kontrast(self):
        rader = skanning(self.null["ark1"])
        for rad in rader[1:]:
            rad[1] = 42
        with self.assertRaisesRegex(ValueError, "samme lysverdi"):
            self.kart(rader)

    def test_manuell(self):
        fil = VERKTOY / "raadata/sim_fjellkartlegging_ark1.csv"
        kart = les_kart("egen", fil=fil, null=(25, 80), trinn=(32, -21),
                        graatrapp=[6, 24, 43, 61, 80])
        np.testing.assert_equal(kart, les_kart("sim"))
