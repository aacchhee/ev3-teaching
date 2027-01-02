"""Fra egne filer eller bildetellinger til målingene i ukeprogrammene."""
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import VERKTOY, np, start, unittest
from bolgemaling import vis_knuter

FARGER = {6: "tom", 5: "ulv", 4: "geit", 2: "kaal"}
FELT = ("elapsed_ms,event,event_seq,p1_pressed,p2_pressed,p3_color_id,B_deg,C_deg,"
        "v_b,v_u,v_g,v_k,v_cargo,v_feilkode,v_ferdig\n")
TUR = FELT + """0,0,0,0,1,4,0,0,,,,,,,
20,0,0,0,1,4,0,0,0,0,0,0,2,0,0
21,1,1,,,,,,0,0,0,0,2,0,0
21,3,2,,,,,,0,0,0,0,2,0,0
40,0,0,0,0,4,1,1,0,0,0,0,2,0,0
60,0,0,1,0,4,2,2,0,0,0,0,2,0,0
80,0,0,1,0,4,2,2,0,0,0,0,2,0,0
92,4,3,,,,,,0,0,0,0,2,0,0
100,0,0,1,0,4,2,2,1,0,1,0,2,0,0
120,0,0,1,0,6,2,2,1,0,1,0,2,0,1
140,0,0,1,0,6,2,2,1,0,1,0,2,0,1
"""
AVVIST = FELT + """0,0,0,0,1,5,0,0,,,,,,,
20,0,0,0,1,5,0,0,0,0,0,0,1,0,0
22,1,1,,,,,,0,0,0,0,1,0,0
22,2,2,,,,,,0,0,0,0,1,0,2
40,0,0,0,1,5,0,0,0,0,0,0,1,0,2
60,0,0,0,1,5,0,0,0,0,0,0,1,0,2
"""


def tomtur():
    rader = ["elapsed_ms,p1_pressed,p2_pressed,p3_color_id,v_feilkode,v_ferdig", "0,0,0,6,,"]
    for i in range(1, 128):
        etappe, fase = divmod(i-1, 10)
        kai = etappe % 2
        foran, bak = (kai, 1-kai) if fase < 3 or etappe == 12 else (0, 0)
        rader.append(f"{50*i},{foran},{bak},6,0,{int(i >= 126)}")
    return rader


class Ferje(unittest.TestCase):
    def test_flere_opptak_med_merkede_hendelser(self):
        with TemporaryDirectory() as mappe:
            a = Path(mappe) / "prøve 1.csv"
            b = Path(mappe) / "prøve 2.csv"
            valg = dict(kilde="egen", kontroll=True, farger=FARGER, kontrollproever=[(str(a), []), (str(b), [])])
            a.write_text(AVVIST)
            b.write_text(TUR)
            svar, _ = start("ferje/uke11", **valg)
            self.assertEqual(list(svar["d"]["hendelse"]), ["valg", "avvist", "valg", "avgang", "ankomst"])
            b.write_text(TUR.replace("40,0,0,0,0,4,", "40,0,0,0,0,6,"))
            with self.assertRaisesRegex(ValueError, "prøve 2.*Lasten.*0000"):
                start("ferje/uke11", **valg)
            b.write_text(AVVIST.replace("60,0,0,0,1,5,", "60,0,0,1,0,5,"))
            with self.assertRaisesRegex(ValueError, "prøve 2.*avvisning"):
                start("ferje/uke11", **valg)
            b.write_text(AVVIST)
            with self.assertRaisesRegex(ValueError, "samme innhold"):
                start("ferje/uke11", **valg)

    def test_merke_midt_mellom_to_maalinger(self):
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "ferje.csv"
            valg = dict(kilde="egen", kontroll=True, farger=FARGER, kontrollproever=[(str(fil), [])])
            for tekst in (AVVIST.replace("22,", "30,"), TUR.replace("92,", "90,")):
                fil.write_text(tekst)
                start("ferje/uke11", **valg)
            for tekst in (TUR.replace("21,", "30,"),
                          TUR.replace("92,", "90,").replace("100,0,0,1,0,4,", "100,0,0,1,0,6,")):
                fil.write_text(tekst)
                with self.assertRaisesRegex(ValueError, "Uklart"):
                    start("ferje/uke11", **valg)

    def test_hendelser_uten_sluttkontroll(self):
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "mangler.csv"
            for antall in (1, 2):
                fil.write_text("\n".join(rad.rsplit(",", antall)[0] for rad in TUR.splitlines()[:-2]) + "\n")
                with self.assertRaisesRegex(ValueError, "ferdig og feilkode"):
                    start("ferje/uke11", kilde="egen", kontroll=True, farger=FARGER, kontrollproever=[(str(fil), [])])

    def test_egne_notater(self):
        fil = str(VERKTOY / "raadata/sim_ferje_proeve2.csv")
        valg = dict(kilde="egen", kontroll=True, farger={6: "tom", 2: "geit"})
        notat = [(200, 1, "0000", "geit"), (400, 3, "0000", "geit"), (3800, 4, "0000", "geit")]
        svar, _ = start("ferje/uke11", kontrollproever=[(fil, notat)], **valg)
        self.assertEqual(svar["d"]["hendelse"][-1], "ankomst")
        avvist = [notat[0], (3800, 2, "0000", "geit")]
        with self.assertRaisesRegex(ValueError, "avgangskaia"):
            start("ferje/uke11", kontrollproever=[(fil, avvist)], **valg)

    def test_ulv_alene_paa_foerste_tur(self):
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "ulv.csv"
            # Bytt geit med ulv i farge, last og sluttkode.
            tekst = TUR.replace(",0,2,0,0", ",0,1,0,0").replace(",1,0,1,0,2,0,", ",1,1,0,0,1,0,")
            fil.write_text(tekst.replace(",1,4,", ",1,5,").replace(",0,4,", ",0,5,"))
            with self.assertRaisesRegex(ValueError, "Utrygg overfart"):
                start("ferje/uke11", kilde="egen", kontroll=True, farger=FARGER, kontrollproever=[(str(fil), [])])

    def test_seks_rundturer(self):
        rader = tomtur()
        with TemporaryDirectory() as mappe:
            fil = Path(mappe) / "tomtur.csv"
            valg = dict(kilde="egen", farger=FARGER, tomtur=str(fil), rundturer=6)
            fil.write_text("\n".join(rader))
            svar, _ = start("ferje/uke13", **valg)
            self.assertEqual(sum(svar["d"]["hendelse"] == "ankomst"), 13)
            self.assertEqual(sum(svar["d"]["hendelse"] == "avgang"), 12)
            stille = [rader[0].replace("v_feilkode", "B_deg,C_deg,v_feilkode")]
            for rad in rader[1:]:
                startfelt, feil, ferdig = rad.rsplit(",", 2)
                stille.append(f"{startfelt},0,0,{feil},{ferdig}")
            fil.write_text("\n".join(stille))
            with self.assertRaisesRegex(ValueError, "Hjulet"):
                start("ferje/uke13", **valg)
            fil.write_text("\n".join(rader[:40] + rader[43:]))
            with self.assertRaisesRegex(ValueError, "Tidshull"):
                start("ferje/uke13", **valg)


class Bolge(unittest.TestCase):
    def test_modell_folger_fortegnet_paa_vei_ut(self):
        valg = dict(kilde="egen", bilder_s=120, skala=1000, lengde_m=2.4, vis_modell=True)
        for fortegn in (1, -1):
            ut = [(19, 450, 8*fortegn), (31, 1050, 8*fortegn)]
            svar, _ = start("bolger/uke8", utreise=ut, kontroll=True, retur=[(85, 1050, -7*fortegn)], **valg)
            signal = np.asarray(svar["signal"]) * fortegn
            self.assertGreater(signal[0], 0.9)
            self.assertLess(signal.min(), -0.9)
            # c = 6 m/s. Modellens tidssteg er dx/c.
            self.assertAlmostEqual(31 + signal.argmin() * 2.4 / 220 / 6 * 120, 85, delta=0.5)

    def test_vent_med_retur_og_sjekk_merke_b(self):
        valg = dict(kilde="egen", bilder_s=120, skala=1000, lengde_m=2.4, utreise=[(19, 450, 8), (31, 1050, 8)])
        for retur in [[(85, 2550, 7)], [(85, 450, 7)], [(30, 1050, 7)]]:
            _, tekst = start("bolger/uke8", retur=retur, **valg)
            self.assertNotIn("Retur", tekst)
            with self.assertRaises(ValueError):
                start("bolger/uke8", kontroll=True, retur=retur, **valg)

    def test_knuter_og_telling(self):
        valg = dict(egne=True, knuteskala=800, lengde_m=2.4, knuter_px=[960, 4800], telling=[35, 497, 120, 10])
        with self.assertRaisesRegex(ValueError, "utenfor snora"):
            vis_knuter(valg)
        valg["knuter_px"] = [960, 1921]
        vis_knuter(valg)
        for antall in (None, 1.5, np.nan):
            valg["telling"][-1] = antall
            with self.assertRaises(ValueError):
                vis_knuter(valg)

    def test_haandhjul_uten_motor(self):
        valg = dict(kilde="egen", knuteskala=1000, telling=(36, 498, 120, 10))
        svar, _ = start("bolger/uke9", knuter_px=[1200, 2400], **valg)
        self.assertNotIn("f_motor", svar)
        self.assertAlmostEqual(svar["f_video"], 1200/462)
        for knuter in [[np.nan, 2400], [-1, 2400], [1200, 1200]]:
            with self.assertRaises(ValueError):
                vis_knuter(knuter_px=knuter, **valg)
