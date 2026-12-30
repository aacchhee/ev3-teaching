from test_bil import start, np, unittest


class Bevegelse(unittest.TestCase):
    def test_turer(self):
        for kontroll in [False, True]:
            for prosjekt, felt in [("kjorelengde", ["hjul", "S"]), ("merker_og_smuss", ["x", "xr", "u", "ren"])]:
                a, _ = start(prosjekt, kontroll=kontroll)
                b, _ = start(prosjekt, kilde="sim", kontroll=kontroll)
                for navn in felt:
                    np.testing.assert_allclose(a[navn], b[navn])
                if prosjekt == "kjorelengde" and kontroll:
                    for k in ("slutt_mm", "B_grad", "baand_mm"):
                        np.testing.assert_equal(a["k"][k], b["k"][k])

    def test_lys(self):
        b, _ = start("lysfolger", kilde="sim", kontroll=True)
        for i in range(1, 6):
            navn = f"steg{i}"
            a, _ = start("lysfolger", kontroll=True, prove=navn)
            np.testing.assert_equal(a["I"], b["I"])
            np.testing.assert_equal(a["lys"], b["lys"])
            np.testing.assert_equal(a["k"]["lys_pct"], b["k"]["lys_pct"][b["k"]["forsok"] == navn])
