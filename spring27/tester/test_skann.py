from test_bil import np, start, unittest


class Skann(unittest.TestCase):
    def test_kart(self):
        a, logg = start("fjellkartlegging/uke1")
        b, _ = start("fjellkartlegging/uke1", kilde="sim")
        np.testing.assert_equal(a["kart"], b["kart"])
        self.assertEqual(np.isfinite(a["kart"]).sum(), 118)
        self.assertNotIn("Gradient", logg)
        self.assertNotIn("Kontroll (m)", logg)
        self.assertAlmostEqual(a["kart"][2, 2], 100 + 500 / 19)
        for program in ("fjellkartlegging/uke2", "fjellkartlegging/uke3"):
            c, logg = start(program)
            np.testing.assert_equal(c["kart"], a["kart"])
            self.assertIn("Gradient", logg)
            self.assertNotIn("Kontroll (m)", logg)
        k, logg = start("fjellkartlegging/uke3", kontroll=True)
        tabell, _ = start("fjellkartlegging/uke3", kontroll=True, kilde="sim")
        np.testing.assert_equal(k["kart"], tabell["kart"])
        np.testing.assert_equal(np.isfinite(k["kart"]), np.isnan(a["kart"]))
        self.assertEqual(logg.count("Kontroll (m)"), 3)

    def test_bilder(self):
        for ark in ["ark1", "ark2"]:
            for venstre in [0, 6]:
                for kontroll in [False, True]:
                    valg = dict(forsok=ark, venstre=venstre, kontroll=kontroll)
                    a, logg = start("bilderekonstruksjon/uke6", **valg)
                    b, _ = start("bilderekonstruksjon/uke6", kilde="sim", **valg)
                    self.assertIn("Arbeid 103 Kontroll 18", logg)
                    np.testing.assert_equal(a["rand"], b["rand"])
                    if kontroll:
                        np.testing.assert_equal(a["original"], b["original"])
                    else:
                        self.assertNotIn("original", a)
