from test_bil import np, start, unittest


class Bevegelse(unittest.TestCase):
    def test_turer(self):
        a, _ = start("kjorelengde/uke1")
        b, _ = start("kjorelengde/uke1", kilde="sim")
        np.testing.assert_allclose(a["hjul"], b["hjul"])
        for kontroll in [False, True]:
            for prosjekt, felt in [("kjorelengde/uke3", ["S"]), ("merker_og_smuss/uke6", ["x", "xr", "u", "ren"])]:
                a, _ = start(prosjekt, kontroll=kontroll)
                b, _ = start(prosjekt, kilde="sim", kontroll=kontroll)
                for navn in felt:
                    np.testing.assert_allclose(a[navn], b[navn])
                if prosjekt == "kjorelengde/uke3" and kontroll:
                    for k in ("slutt_mm", "B_grad", "baand_mm"):
                        np.testing.assert_equal(a["k"][k], b["k"][k])

    def test_lys(self):
        b, _ = start("lysfolger/uke3", kilde="sim", kontroll=True)
        for i in range(1, 6):
            navn = f"steg{i}"
            a, _ = start("lysfolger/uke3", kontroll=True, prove=navn)
            np.testing.assert_equal(a["I"], b["I"])
            np.testing.assert_equal(a["lys"], b["lys"])
            np.testing.assert_equal(a["k"]["lys_pct"], b["k"]["lys_pct"][b["k"]["forsok"] == navn])
