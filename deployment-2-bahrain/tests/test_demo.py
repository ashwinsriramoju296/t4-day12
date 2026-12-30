import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "manama_solar_2025-11.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "bahrain-solar-yield")
        self.assertEqual(s["days"], 30)
        self.assertEqual(s["reference_kwp"], 5.0)


if __name__ == "__main__":
    unittest.main()
