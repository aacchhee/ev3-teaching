from test_bil import VERKTOY, np, start, unittest


class Bolge(unittest.TestCase):
    def test_lys(self):
        for fart in "AB":
            for kontroll in (False, True):
                a, logg = start("transportband/uke9", kontroll=kontroll, forsok=fart)
                b, _ = start("transportband/uke9", kontroll=kontroll, forsok=fart, kilde="sim")
                for k in ["t", "s1", "ut", "c"] + (["s2", "tk"] if kontroll else []):
                    np.testing.assert_allclose(a[k], b[k])
                self.assertEqual("Sensor 4" in logg, kontroll)
                self.assertEqual("s2" in a, kontroll)
        with self.assertRaises(ValueError):
            a["merker"](np.arange(8), np.array([0, 1, 1, 0, 1, 1, 1, 0]))

    def test_film(self):
        for program, valg, felt in [
            ("bolger/uke8", dict(kontroll=True, vis_modell=True), ["signal", "x", "t"]),
            ("bolger/uke9", {}, ["f_motor", "steder", "f_video"]),
        ]:
            a, _ = start(program, **valg)
            b, _ = start(program, kilde="sim", **valg)
            for navn in felt:
                np.testing.assert_allclose(a[navn], b[navn])
        start("bolger/uke7", kilde="egen", bilder_s=100, skala=500, lengde_m=1.1,
              utreise=[(3, 110, 2), (9, 200, 1)])
        valg = dict(kilde="egen", knuter_px=[100, 200], knuteskala=500, telling=(0, 200, 100, 8))
        a, _ = start("bolger/uke9", **valg)
        self.assertNotIn("f_motor", a)
        valg.update(motorfil=str(VERKTOY / "raadata/sim_bolger_motor.csv"),
                    motortider=(0, 2), veiv_per_runde=3)
        with self.assertRaises(ValueError):
            start("bolger/uke9", **valg)
        start("bolger/uke9", bekreftet=True, **valg)
