"""Exercise the actual CTM cells on synthetic Brick Studio recordings."""
from contextlib import chdir, redirect_stdout
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

import matplotlib
matplotlib.use("Agg")
import numpy as np


class ReaderTest(unittest.TestCase):
    def test_cells(self):
        path = Path(__file__).resolve().parent
        source = (path / "ev3.qmd").read_text(encoding="utf-8")
        setup, read, inspect = re.findall(r"```\{\.pyodide-python\}\n(.*?)\n```", source, re.S)
        ns = {}
        import sys
        sys.path.insert(0, str(path.parent / "kode"))
        from opptak import les_opptak
        ns["les_opptak"] = les_opptak
        with TemporaryDirectory() as folder, chdir(folder), redirect_stdout(StringIO()) as log:
            exec(setup, ns)
            exec(read, ns)
            self.assertEqual(ns["data"], {})
            Path("a.csv").write_bytes((path / "simulert-tur.csv").read_bytes())
            Path("b.CSV").write_bytes(b"\xef\xbb\xbfelapsed_ms,p1_pressed\r\n0,1\r\n")
            Path("other.csv").write_text("tid_s;nivaa_cm\n0;10\n")
            exec(read, ns)
            exec(inspect, ns)
            self.assertEqual(ns["data"]["B_deg"][0], 40)
            self.assertAlmostEqual(np.diff(ns["tid"]).max(), 0.1)
            self.assertIn("2550 mm", log.getvalue())
            self.assertIn("other.csv ble hoppet over", log.getvalue())
            self.assertEqual(ns["vis_opptak"](2)[1]["p1_pressed"].tolist(), [1])
            self.assertEqual(ns["vis_opptak"](3), (None, {}))
            for text in ["elapsed_ms,A_deg,A_deg\n0,1,1", "elapsed_ms,A_deg\n0,1\n0,2",
                         "elapsed_ms,A_deg\n1,nan", "elapsed_ms,A_deg\n0,1,2"]:
                Path("bad.csv").write_text(text)
                with self.assertRaises(ValueError):
                    ns["les_opptak"](Path("bad.csv"))


if __name__ == "__main__":
    unittest.main()
