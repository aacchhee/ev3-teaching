from test_bil import VERKTOY, np, start, unittest
from diskret import logg, naer
from opptak import les_opptak


class Diskret(unittest.TestCase):
    def test_uker(self):
        for program in ("sorteringskarusell/uke12", "sorteringskarusell/uke13", "ferje/uke12", "ferje/uke14"):
            start(program)
        for program in ("ferje/uke10", "sorteringskarusell/uke10", "sorteringskarusell/uke11", "ferje/uke11", "sorteringskarusell/uke14", "ferje/uke13"):
            for kilde in ("raa", "sim"):
                _, tekst = start(program, kilde=kilde)
                self.assertNotIn("_kontroll", tekst)
                if program in ("sorteringskarusell/uke11", "ferje/uke11"):
                    _, tekst = start(program, kilde=kilde, kontroll=True)
                    self.assertIn("_kontroll", tekst)
        for kontroll in (False, True):
            a, _ = start("sorteringskarusell/uke11", kontroll=kontroll)
            b, _ = start("sorteringskarusell/uke11", kilde="sim", kontroll=kontroll)
            for felt in ("motor_grad", "plass", "farge"):
                np.testing.assert_equal(np.asarray(a["d"][felt]), b["d"][felt])
        a, _ = start("ferje/uke13")
        b, _ = start("ferje/uke13", kilde="sim")
        np.testing.assert_allclose(a["d"]["tid_s"] - 0.2, b["d"]["tid_s"])

    def test_markorer(self):
        d = les_opptak(VERKTOY / "raadata/sim_ferje_proeve2.csv")
        koder = {6: "tom", 2: "geit"}
        felt = dict(v_b=0, v_u=0, v_g=0, v_k=0, v_cargo=2)
        d["merker"] = [(200, 1, felt), (200, 2, felt)]
        rader, kode = logg(d, [], koder)
        self.assertEqual([r[1] for r in rader], ["valg", "avvist"])
        self.assertEqual(kode, "0000")
        d["merker"] = [(200, 1, felt), (400, 3, felt), (3800, 4, felt)]
        rader, kode = logg(d, [], koder)
        self.assertEqual(rader[-1][2], "0000")
        self.assertNotEqual(kode, "0000")
        d["p1_pressed"][:] = 0
        with self.assertRaisesRegex(ValueError, "ankomst"):
            logg(d, [], koder)
        d["merker"][-1] = (3800, 5, felt)
        self.assertEqual(logg(d, [], koder)[1], "0000")
        for felt["v_b"] in [None, np.nan, 0.5]:
            with self.assertRaises(ValueError):
                logg(d, [], koder)
        with self.assertRaises(ValueError):
            naer(d["elapsed_ms"], 25)
        with self.assertRaises(ValueError):
            naer(np.array([0, 120]), 60, (np.array([1, 1]),))
