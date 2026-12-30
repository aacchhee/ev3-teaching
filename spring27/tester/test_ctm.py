"""Prøv råfiler med tilstand og merker gjennom CTMs vanlige filinngang."""
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import KODE, np, start, unittest
from diskret import logg
from kjore import innstilling
from opptak import les_opptak


class Utvidet(unittest.TestCase):
    def test_tur_uten_falske_maalinger(self):
        for nr in (1, 2):
            linjer = (KODE / f"raadata/sim_B1b_{nr}.csv").read_text().splitlines()
            tekst = ["elapsed_ms,event,event_seq,p4_range_mm,B_deg,C_deg,v_fase"]
            for i, rad in enumerate(linjer[1:]):
                tid, verdier = rad.split(",", 1)
                fase = "" if i == 0 else str(sum(int(tid) >= grense for grense in (300, 1200, 2100, 3000)))
                tekst.append(f"{tid},0,0,{verdier},{fase}")
                if tid == "3000":
                    tekst += [f"{tid},7,1,,,,4", f"{tid},4,2,,,,4"]
            with TemporaryDirectory() as mappe:
                fil = Path(mappe) / "ny tur.csv"
                fil.write_text("\n".join(tekst))
                d = les_opptak(fil)
                self.assertTrue(np.isnan(d["v_fase"][0]))
                self.assertEqual(d["v_fase"][1], 0)
                self.assertEqual([m[1] for m in d["merker"]], [7, 4])
                a, logg = start("B1b", kilde="egen", kontroll=nr == 2, omkrets_mm=176,
                             **{f"tur{nr}": str(fil)})
                self.assertIn("Bremsekommando (s) 3.0", logg)
                b, _ = start("B1b", kontroll=nr == 2)
                for navn in ("t", "sh", "v", "vh", "feil"):
                    np.testing.assert_equal(a[navn], b[navn])

                for slutt in (18, 50, 62):
                    fil.write_text("\n".join(tekst[:slutt]))
                    with self.assertRaises(ValueError):
                        start("B1b", kilde="egen", omkrets_mm=176, tur1=str(fil))
                tekst[-1] = tekst[-1][:-1] + "9"
                fil.write_text("\n".join(tekst))
                with self.assertRaisesRegex(ValueError, "Avbrutt tur"):
                    start("B1b", kilde="egen", omkrets_mm=176, tur1=str(fil))

    def test_samtidige_hendelser(self):
        tekst = """elapsed_ms,event,event_seq,p1_pressed,p2_pressed,p3_color_id,v_b,v_u,v_g,v_k,v_cargo
0,0,0,0,1,0,,,,,
40,0,0,0,1,0,0,0,0,0,4
42,1,1,,,,0,0,0,0,4
42,2,2,,,,0,0,0,0,4
"""
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "kai.csv"
            fil.write_text(tekst)
            rader, kode = logg(les_opptak(fil), [], {6: "tom"})
            self.assertEqual(kode, "0000")
            self.assertEqual([r[1] for r in rader], ["valg", "avvist"])
            self.assertEqual(rader[0][3], "ukjent")
            fil.write_text(tekst.replace("42,2,2", "42,2,3"))
            with self.assertRaises(ValueError):
                les_opptak(fil)

    def test_innstilling(self):
        d = {"v_duration_s": np.array([np.nan, 0.75, 0.75])}
        self.assertEqual(innstilling(d, "v_duration_s", None), 0.75)
        with self.assertRaises(ValueError):
            innstilling(d, "v_duration_s", 1)
