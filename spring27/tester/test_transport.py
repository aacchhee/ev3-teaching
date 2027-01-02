"""Prøv begge hastigheter i C1 med originale kolonnenavn og en felles klokke."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import plt, unittest
from papirbane import vis_transport


def opptak(fart, slutt=180, godkjent=1, graa=True):
    def lys(x):
        if min(abs(x - 196), abs(x - 226)) < 5:
            return 10
        return round(80 - 40 * max(0, 1 - abs(x - 258) / 16))

    rader = ["elapsed_ms,p3_light_pct,p4_light_pct,C_deg,v_fart,v_vei,v_godkjent",
             "0,80,80,350,,,"]
    for i in range(1, int((50 + slutt) * 40 / fart) + 33):
        mm = min(50 + slutt, i * fart / 40)
        vei = mm if mm < 50 else mm - 50
        ok = godkjent if i > (50 + slutt) * 40 / fart + 20 else 0
        bak = 80 if not graa and mm + 56 >= 242 else lys(mm + 56)
        rader.append(f"{i*25},{lys(mm+128)},{bak},{350+round(10.23*mm)},{fart},{vei},{ok}")
    return "\n".join(rader) + "\n"


class Transport(unittest.TestCase):
    def setUp(self):
        mappe = TemporaryDirectory()
        self.addCleanup(mappe.cleanup)
        self.addCleanup(plt.close, "all")
        self.fil = Path(mappe.name) / "tur.csv"

    def les(self, fart, forsok="A", kontroll=False, **valg):
        self.fil.write_text(opptak(fart, **valg), encoding="ascii")
        with redirect_stdout(StringIO()):
            return vis_transport("egen", forsok, filer={forsok: str(self.fil)},
                                 avstand_mm=72, kalibrering=((10, 80), (10, 80)),
                                 dt=0.0125, kontroll=kontroll)

    def test_prediksjon_og_kontroll(self):
        for fart, navn in [(10, "A"), (20, "B")]:
            blind = self.les(fart, navn)
            self.assertAlmostEqual(blind["c"], fart)
            self.assertNotIn("s2", blind)
            fasit = self.les(fart, navn, kontroll=True)
            self.assertIn("s2", fasit)
            self.assertTrue((blind["ut"] == fasit["ut"]).all())

    def test_avbrudd_etter_graafelt(self):
        with self.assertRaisesRegex(ValueError, "godkjent"):
            self.les(10, slutt=174, godkjent=0)

    def test_feil_fart_og_manglende_kontroll(self):
        with self.assertRaisesRegex(ValueError, "fart"):
            self.les(10, "B")
        with self.assertRaisesRegex(ValueError, "grå topp"):
            self.les(20, "B", graa=False)
