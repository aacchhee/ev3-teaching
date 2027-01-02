"""Les syntetiske CSV-filer med samme kanaler, tilstander og merker som A2 og D1."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from test_bil import plt, start, unittest
from lysmaling import _lysdata, vis_lys


def lysfil(c0, b0, punkter):
    rader = ["elapsed_ms,p1_pressed,p3_ambient_pct,B_deg,C_deg,v_ready,v_ferdig",
             f"0,1,40,{b0},{c0},,"]
    t = 50
    for a, b in punkter:
        c = c0 - 195 - 3 * a
        v = b0 + round(5 * b)
        for klar in (0, 1, 1, 1):
            rader.append(f"{t},0,{50 + a//5},{v},{c},{klar},0")
            t += 50
    for ferdig in (0, 1, 1):
        rader.append(f"{t},0,40,{b0},{c0-15},0,{ferdig}")
        t += 50
    return "\n".join(rader)


def skivefil(felt, grader, farge=2):
    rader = ["elapsed_ms,event,event_seq,p3_color_id,C_deg,v_place,v_ready,v_ferdig",
             "0,0,0,2,30,,,"]
    t = 50
    for nr, pos in enumerate(felt, 1):
        plass = pos % 12
        motor = 30 + pos * grader
        for i, klar in enumerate((0, 1, 1, 1)):
            rader.append(f"{t},0,0,{farge},{motor},{plass},{klar},0")
            if i == 2:
                rader.append(f"{t+25},1,{nr},,,{plass},1,0")
            t += 50
    for ms in (t, t + 50):
        rader.append(f"{ms},0,0,{farge},{motor},{plass},0,1")
    return "\n".join(rader)


class Dreiefot(unittest.TestCase):
    def setUp(self):
        mappe = TemporaryDirectory()
        self.addCleanup(mappe.cleanup)
        self.rot = Path(mappe.name)
        self.addCleanup(plt.close, "all")

    def test_ufullstendig_kontrollsteg(self):
        steg = self.rot / "steg.csv"
        for felt, verdier in (("v_a1", "15"), ("v_a0,v_b0,v_a1,v_b1", "0,0,15,")):
            steg.write_text(f"elapsed_ms,B_deg,{felt}\n0,0,{verdier}\n50,0,{verdier}\n")
            with self.assertRaisesRegex(ValueError, "a0, b0, a1 og b1"):
                _lysdata("egen", {"steg": steg}, None, None, prove=True)

    def test_lys_med_ulike_nullpar_og_avrundet_vipp(self):
        nett, steg = self.rot / "nett.csv", self.rot / "steg.csv"
        punkter = [(a * (-1)**j, (j-3)*40/3) for j in range(7) for a in range(-60, 61, 15)]
        nett.write_text(lysfil(25, 78, punkter))
        maal = [(0, 40/3), (15, 40/3)]
        tekst = lysfil(34, 80, maal)
        steg.write_text(tekst)
        valg = dict(filer=dict(nett=nett, steg=steg), null=dict(nett=(-170, 78), steg=(-161, 80)))
        with redirect_stdout(StringIO()):
            for b in (40/3, 13.33):
                svar = vis_lys("egen", 4, 4, "steg1", True, maal=[(0, b), (15, b)], **valg)
                self.assertEqual(svar["I"].shape, (7, 9))
                self.assertEqual(list(svar["k"]["lys_pct"]), [50, 53])
            with self.assertRaisesRegex(ValueError, "startpunkt"):
                vis_lys("egen", 4, 3, "steg1", True, maal=maal, **valg)
            steg.write_text(tekst.replace(",0,40,80,19,0,1", ",1,40,80,19,0,1"))
            with self.assertRaisesRegex(ValueError, "ny kontakt"):
                vis_lys("egen", 4, 4, "steg1", True, maal=maal, **valg)

    def test_to_runder_og_kopi(self):
        en, to = self.rot / "en.csv", self.rot / "to.csv"
        sett = list(range(12)) + [0]
        valg = dict(kilde="egen", grader=-90, farger={2: "bla", 6: "tom"},
                    runder=[(str(en), sett), (str(to), sett)])
        en.write_text(skivefil(range(13), -90))
        a, _ = start("sorteringskarusell/uke10", **valg)
        self.assertEqual(a["d"]["motor_grad"][-1], -1080)
        to.write_text(en.read_text())
        with self.assertRaisesRegex(ValueError, "samme innhold"):
            start("sorteringskarusell/uke11", kontroll=True, **valg)
        to.write_text(skivefil(range(13), -90, 0))
        b, _ = start("sorteringskarusell/uke11", kontroll=True, **valg)
        self.assertEqual(b["d"]["farge"][0], "ukjent")

    def test_merke_mellom_to_maalinger(self):
        fil = self.rot / "rute.csv"
        valg = dict(kilde="egen", grader=90, farger={2: "bla", 6: "tom"},
                    rutefil=str(fil), observerte=[0, 5, 7])
        tekst = skivefil([0, 5, 7], 90)
        fil.write_text(tekst)
        _, logg = start("sorteringskarusell/uke14", **valg)
        self.assertIn("Beregnet stopp 7", logg)
        for rute in ([5, 5], [5]):
            with self.assertRaisesRegex(ValueError, "avvik ved hopp 2"):
                start("sorteringskarusell/uke14", rute=rute, **valg)
        for feil, melding in [
            (tekst.replace("175,1,1,,,0,1,0", "175,1,1,,,0,0,1"), "målevinduet"),
            (tekst.replace("200,0,0,2,30,0,1", "200,0,0,2,30,1,1"), "v_place"),
            (skivefil([0, 5, 7], 90, -5), "farge-ID"),
            (tekst.rsplit("\n", 1)[0], "Ufullstendig"),
        ]:
            fil.write_text(feil)
            with self.assertRaisesRegex(ValueError, melding):
                start("sorteringskarusell/uke14", **valg)
