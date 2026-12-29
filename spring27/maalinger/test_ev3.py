"""Kjør øvingssiden med samme måleleser som prosjektet."""
from contextlib import chdir, redirect_stdout
from io import StringIO
from pathlib import Path
import re
import unittest

import matplotlib
matplotlib.use("Agg")
import numpy as np


class ReaderTest(unittest.TestCase):
    def test_cell(self):
        path = Path(__file__).resolve().parent
        source = (path / "ev3.qmd").read_text(encoding="utf-8")
        code, = re.findall(r"```\{\.pyodide-python\}\n(.*?)\n```", source, re.S)
        ns = {}
        with chdir(path), redirect_stdout(StringIO()):
            exec(code, ns)
        tur = ns["tur"]
        self.assertEqual(tur["B_deg"][0], 40)
        self.assertEqual(np.diff(tur.elapsed_ms).max(), 100)
        self.assertIn(2550, tur["p4_range_mm"])
        ns["plt"].close("all")


if __name__ == "__main__":
    unittest.main()
