"""Exercise the C++ and Python example in a temporary working directory."""

import csv
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest


class ExampleTest(unittest.TestCase):
    def test_simulation_creates_table_and_plot(self):
        script = Path(__file__).resolve().parents[1] / "Simulation.cpp"
        with TemporaryDirectory() as folder:
            root = Path(folder)
            executable = root / "simulation_run.exe"
            compiler = os.getenv("CXX", "g++")
            subprocess.run([compiler, "-std=c++14", str(script), "-o", str(executable)], check=True, timeout=90)
            subprocess.run([str(executable)], cwd=root, env={**os.environ, "MPLBACKEND": "Agg"},
                           check=True, timeout=90)
            with (root / "epiphyseal_data.csv").open(newline="", encoding="utf-8") as source:
                self.assertIsNotNone(next(csv.DictReader(source), None))
            with (root / "Epiphyseal_Fusion_Graph.png").open("rb") as source:
                self.assertEqual(source.read(8), b"\x89PNG\r\n\x1a\n")
