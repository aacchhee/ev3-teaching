"""Prøv råfiler med tilstand og merker gjennom CTMs vanlige filinngang."""
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import VERKTOY, np, start, unittest
from diskret import logg
from kjore import innstilling
from opptak import les_opptak


class Utvidet(unittest.TestCase):
    def test_tur_uten_falske_maalinger(self):
        for nr in (1, 2):
            linjer = (VERKTOY / f"raadata/sim_robotens_fart_{nr}.csv").read_text().splitlines()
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
                a, logg = start("robotens_fart/uke6", kilde="egen", kontroll=nr == 2, omkrets_mm=176,
                             **{f"tur{nr}": str(fil)})
                self.assertIn("Bremsekommando (s) 3.0", logg)
                b, _ = start("robotens_fart/uke6", kontroll=nr == 2)
                for navn in ("t", "sh", "v", "vh", "feil"):
                    np.testing.assert_equal(a[navn], b[navn])

                for slutt in (18, 50, 62):
                    fil.write_text("\n".join(tekst[:slutt]))
                    with self.assertRaises(ValueError):
                        start("robotens_fart/uke4", kilde="egen", omkrets_mm=176, tur1=str(fil))
                tekst[-1] = tekst[-1][:-1] + "9"
                fil.write_text("\n".join(tekst))
                with self.assertRaisesRegex(ValueError, "Avbrutt tur"):
                    start("robotens_fart/uke4", kilde="egen", omkrets_mm=176, tur1=str(fil))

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

    def test_valg_er_ikke_en_ferdig_tur(self):
        d = les_opptak(VERKTOY / "raadata/sim_ferje_test0.csv")
        valg = [(0, 1, "0000", "tom")]
        with self.assertRaisesRegex(ValueError, "Ufullstendig"):
            logg(d, valg, {6: "tom"})
        self.assertEqual(logg(d, valg, {6: "tom"}, bare_valg=True)[1], "0000")

    def test_ankomst_uten_lossing(self):
        felt = dict(v_b=0, v_u=0, v_g=0, v_k=0, v_cargo=2)
        d = dict(elapsed_ms=np.arange(6)*50, p1_pressed=np.array([0, 0, 0, 1, 1, 1]),
                 p2_pressed=np.array([1, 1, 0, 0, 0, 0]), p3_color_id=np.full(6, 4),
                 merker=[(50, 1, felt), (50, 3, felt), (150, 4, felt)],
                 v_ferdig=np.array([np.nan, 0, 0, 0, -1, -1]), v_feilkode=np.zeros(6))
        for key, bit in zip(("v_b", "v_u", "v_g", "v_k"), (1, 0, 1, 0)):
            d[key] = np.array([np.nan, 0, 0, 0, bit, bit])
        farger = {4: "geit", 6: "tom"}
        with self.assertRaisesRegex(ValueError, "1010"):
            logg(d, [], farger)
        d["v_ferdig"][-2:] = 1
        with self.assertRaisesRegex(ValueError, "lossing"):
            logg(d, [], farger)
        d["p3_color_id"][-2:] = 6
        self.assertEqual(logg(d, [], farger)[1], "1010")

    def test_tomtur_ma_ha_alle_anloep(self):
        from diskret import kai
        fil = VERKTOY / "raadata/sim_ferje_kai.csv"
        self.assertEqual(len(kai("egen", fil, {6: "tom"}, 3)["kai"]), 13)
        with self.assertRaisesRegex(ValueError, "Ufullstendig"):
            kai("egen", fil, {6: "tom"})
