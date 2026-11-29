"""Exercise the C++ and Python example in a temporary working directory."""

import hashlib
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest


class ExampleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "Simulation.cpp"
        workspace = cls.enterClassContext(TemporaryDirectory())
        cls.binary = Path(workspace) / "simulation_run.exe"
        compiler = os.getenv("CXX", "g++")
        subprocess.run(
            [compiler, "-std=c++14", str(source), "-o", str(cls.binary)],
            check=True,
            timeout=90,
        )

    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))

    def run_simulation(self, *options):
        return subprocess.run(
            [str(self.binary), *options], cwd=self.root,
            capture_output=True, text=True, timeout=90,
        )

    def assert_baseline_csv(self):
        # Original main at 771332b, with CRLF converted to LF for the digest.
        expected = "f98f81b6e45f12ba9d591849a940e616f2c52d862815f32ced93062d14cd6be8"
        content = (self.root / "epiphyseal_data.csv").read_bytes()
        self.assertEqual(hashlib.sha256(content).hexdigest(), expected)

    def test_simulation_creates_original_table_and_plot(self):
        result = self.run_simulation()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_baseline_csv()
        with (self.root / "Epiphyseal_Fusion_Graph.png").open("rb") as source:
            self.assertEqual(source.read(8), b"\x89PNG\r\n\x1a\n")

    def test_csv_only_creates_the_same_table_without_plotting(self):
        result = self.run_simulation("--csv-only")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_baseline_csv()
        self.assertFalse((self.root / "plot_fusion.py").exists())
        self.assertFalse((self.root / "Epiphyseal_Fusion_Graph.png").exists())

    def test_unwritable_csv_stops_before_plotting(self):
        (self.root / "epiphyseal_data.csv").mkdir()
        result = self.run_simulation()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Could not open epiphyseal_data.csv", result.stderr)
        self.assertNotIn("Data successfully exported", result.stdout)
        self.assertFalse((self.root / "plot_fusion.py").exists())

    def test_unwritable_plot_script_preserves_the_table(self):
        (self.root / "plot_fusion.py").mkdir()
        result = self.run_simulation()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Could not open plot_fusion.py", result.stderr)
        self.assert_baseline_csv()
        self.assertFalse((self.root / "Epiphyseal_Fusion_Graph.png").exists())

    def test_unwritable_plot_propagates_python_failure(self):
        (self.root / "Epiphyseal_Fusion_Graph.png").mkdir()
        result = self.run_simulation()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Error generating graph", result.stderr)
        self.assertIn("Plotting failed", result.stderr)
        self.assert_baseline_csv()

    def test_argument_errors_do_not_write_outputs(self):
        result = self.run_simulation("--unknown")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Usage:", result.stderr)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_help_does_not_write_outputs(self):
        result = self.run_simulation("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("--csv-only", result.stdout)
        self.assertEqual(list(self.root.iterdir()), [])
