import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from load_data import load_data
from analysis import average, estimated_gdp, group_average, group_gdp, analyze
from numpy_analysis import numpy_analysis


class TestAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_data()

    def test_source(self):
        self.assertEqual(len(self.rows), 1704)
        self.assertEqual(len({r["country"] for r in self.rows}), 142)
        self.assertEqual(len({r["year"] for r in self.rows}), 12)

    def test_groups(self):
        self.assertAlmostEqual(average([r["gdpPercap"] for r in self.rows]), 7215.327081212141, places=5)
        annual = group_average(self.rows, "year", "gdpPercap")
        self.assertEqual(max(annual, key=annual.get), 2007)
        latest = [r for r in self.rows if r["year"] == 2007]
        continents = group_gdp(latest, "continent")
        self.assertEqual(max(continents, key=continents.get), "Asia")
        self.assertAlmostEqual(sum(continents.values()) / 1e12, sum(estimated_gdp(r) for r in latest) / 1e12)

    def test_output(self):
        output = "\n".join(analyze(self.rows) + numpy_analysis(self.rows))
        self.assertIn("1704", output)
        self.assertIn("(1704, 2)", output)
        self.assertIn("534", output)


if __name__ == "__main__":
    unittest.main()
