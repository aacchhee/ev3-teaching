from test_bil import start, np, unittest


class Skann(unittest.TestCase):
    def test_kart(self):
        for kontroll in (False, True):
            a, _ = start("A1", kontroll=kontroll, vis_stier=True)
            b, _ = start("A1", kilde="sim", kontroll=kontroll)
            np.testing.assert_equal(a["Z"], b["Z"])
            if kontroll:
                np.testing.assert_equal(a["K"], b["K"])
            else:
                self.assertNotIn("K", a)

    def test_bilder(self):
        for ark in ["ark1", "ark2"]:
            for venstre in [0, 6]:
                for kontroll in [False, True]:
                    valg = dict(forsok=ark, venstre=venstre, kontroll=kontroll)
                    a, logg = start("B2", **valg)
                    b, _ = start("B2", kilde="sim", **valg)
                    self.assertIn("Arbeid 103 Kontroll 18", logg)
                    np.testing.assert_equal(a["rand"], b["rand"])
                    if kontroll:
                        np.testing.assert_equal(a["original"], b["original"])
                    else:
                        self.assertNotIn("original", a)
