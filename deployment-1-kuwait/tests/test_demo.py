import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "appointments_sample.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "kuwait-clinic-noshow")
        self.assertEqual(s["rows"], 120)
        self.assertEqual(len(s["sample_rows"]), 3)
        self.assertIn("HIGH", s["bands"])


if __name__ == "__main__":
    unittest.main()
