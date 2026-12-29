from test_bil import start, np, unittest, KODE


class Bolge(unittest.TestCase):
    def test_lys(self):
        for fart in "AB":
            for kontroll in (False, True):
                a, logg = start("C1", kontroll=kontroll, forsok=fart)
                b, _ = start("C1", kontroll=kontroll, forsok=fart, kilde="sim")
                for k in ["t", "s1", "ut", "c"] + (["s2", "tk"] if kontroll else []):
                    np.testing.assert_allclose(a[k], b[k])
                self.assertEqual("Sensor 4" in logg, kontroll)
                self.assertEqual("s2" in a, kontroll)
        with self.assertRaises(ValueError):
            a["merker"](np.arange(8), np.array([0, 1, 1, 0, 1, 1, 1, 0]))

    def test_film(self):
        a, _ = start("C2", kontroll=True, vis_modell=True, vis_knuter=True)
        b, _ = start("C2", kilde="sim", kontroll=True, vis_modell=True, vis_knuter=True)
        for felt in ("f_motor", "signal", "steder"):
            np.testing.assert_allclose(a[felt], b[felt])
        valg = dict(kilde="egen", bilder_s=100, skala=500, lengde_m=1.1,
                    utreise=[(3, 110, 2), (9, 200, 1)], vis_knuter=True,
                    knuter_px=[100, 200], knuteskala=500, telling=(0, 200, 100, 8))
        a, _ = start("C2", **valg)
        self.assertNotIn("f_motor", a)
        valg.update(motorfil=str(KODE / "raadata/sim_C2_motor.csv"),
                    motortider=(0, 2), veiv_per_runde=3)
        with self.assertRaises(ValueError):
            start("C2", **valg)
        start("C2", bekreftet=True, **valg)
