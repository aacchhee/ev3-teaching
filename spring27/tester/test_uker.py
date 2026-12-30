"""Ukeprogrammene skal kunne kjøres hver for seg, også i omvendt rekkefølge."""
import re

from test_bil import KODE, start, unittest


class Ukeprogram(unittest.TestCase):
    def test_selvstendige_uker(self):
        for side in (KODE.parent / "nett").glob("*.qmd"):
            programmer = re.findall(r'::: \{prosjekt="(\w+)"(?: program="(\w+)")?\}', side.read_text(encoding="utf-8"))
            for prosjekt, program in reversed(programmer):
                with self.subTest(side=side.name, program=program or prosjekt):
                    _, logg = start(program or prosjekt)
                    self.assertTrue(logg.strip())
                    self.assertNotIn("_kontroll", logg)

    def test_forste_uke(self):
        for navn, senere in [
            ("lysfolger", "Naboer langs"),
            ("kjorelengde", "Gjennomsnittlig kjørelengde"),
            ("merker_og_smuss", "etter 2 steg"),
            ("robotens_fart", "absolutt avvik"),
            ("bilderekonstruksjon", "Største endring"),
            ("transportband", "Couranttall"),
            ("bolger", "Retur"),
            ("sorteringskarusell", "Forslag"),
            ("ferje", "Forslag"),
        ]:
            with self.subTest(program=navn):
                _, logg = start(navn)
                self.assertNotIn(senere, logg)

    def test_ingen_tidlig_rekonstruksjon(self):
        for kilde in ("raa", "sim"):
            rand, _ = start("bilderekonstruksjon", kilde=kilde)
            self.assertEqual(set(rand), {"rand"})
            anslag, _ = start("naboverdier", kilde=kilde)
            self.assertEqual(set(anslag), {"rand", "u"})
