"""Ukeprogrammene skal kunne kjøres hver for seg, også i omvendt rekkefølge."""
from test_bil import ROT, start, unittest


class Ukeprogram(unittest.TestCase):
    def test_selvstendige_uker(self):
        for fil in sorted((ROT / "uker").glob("*/uke*.py"), reverse=True):
            navn = f"{fil.parent.name}/{fil.stem}"
            with self.subTest(navn):
                _, logg = start(navn)
                self.assertTrue(logg.strip())
                self.assertNotIn("_kontroll", logg)

    def test_forste_uke(self):
        for navn, senere in [
            ("lysfolger/uke1", "Naboer langs"),
            ("kjorelengde/uke1", "Gjennomsnittlig kjørelengde"),
            ("merker_og_smuss/uke4", "etter 2 steg"),
            ("robotens_fart/uke4", "absolutt avvik"),
            ("bilderekonstruksjon/uke4", "Største endring"),
            ("transportband/uke7", "Couranttall"),
            ("bolger/uke7", "Retur"),
            ("sorteringskarusell/uke10", "Forslag"),
            ("ferje/uke10", "Forslag"),
        ]:
            with self.subTest(program=navn):
                _, logg = start(navn)
                self.assertNotIn(senere, logg)

    def test_ingen_tidlig_rekonstruksjon(self):
        for kilde in ("raa", "sim"):
            rand, _ = start("bilderekonstruksjon/uke4", kilde=kilde)
            self.assertEqual(set(rand), {"rand"})
            anslag, _ = start("bilderekonstruksjon/uke5", kilde=kilde)
            self.assertEqual(set(anslag), {"rand", "u"})
