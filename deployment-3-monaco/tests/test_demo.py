import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "nice_weather_2025-11.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "monaco-heli-vfr-gate")
        self.assertEqual(s["rows"], 120)
        self.assertEqual(s["days"], 5)


if __name__ == "__main__":
    unittest.main()
