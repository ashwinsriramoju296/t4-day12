import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_appointment, summarise

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "appointments_sample.csv")


class TestScore(unittest.TestCase):
    def test_load_rows(self):
        rows = load_rows(DATA)
        self.assertEqual(len(rows), 120)
        self.assertTrue(all(isinstance(r["age"], int) for r in rows))
        self.assertTrue(all(isinstance(r["lead_days"], int) for r in rows))
        self.assertTrue(all(r["gender"] in ("F", "M") for r in rows))

    def test_lead_days_not_negative(self):
        rows = load_rows(DATA)
        self.assertTrue(all(r["lead_days"] >= 0 for r in rows))
        self.assertGreater(max(r["lead_days"] for r in rows), 0)

    def test_observed_no_show_count(self):
        rows = load_rows(DATA)
        s = summarise(rows)
        self.assertEqual(s["observed_no_shows"], 22)
        self.assertEqual(s["observed_no_show_rate"], 0.1833)

    def test_high_band_with_reasons(self):
        row = {"appointment_id": "1", "lead_days": 40, "age": 20, "scholarship": 1,
               "sms_received": 0, "alcoholism": 0}
        out = score_appointment(row)
        self.assertEqual(out["band"], "HIGH")
        self.assertGreaterEqual(out["points"], 4)
        self.assertEqual(len(out["reasons"]), 4)

    def test_medium_band(self):
        row = {"appointment_id": "2", "lead_days": 10, "age": 40, "scholarship": 0,
               "sms_received": 0, "alcoholism": 0}
        out = score_appointment(row)
        self.assertEqual(out["band"], "MEDIUM")
        self.assertEqual(out["points"], 2)

    def test_low_band(self):
        row = {"appointment_id": "3", "lead_days": 3, "age": 40, "scholarship": 0,
               "sms_received": 1, "alcoholism": 0}
        out = score_appointment(row)
        self.assertEqual(out["band"], "LOW")
        self.assertEqual(out["reasons"], [])

    def test_bands_partition_rows(self):
        rows = load_rows(DATA)
        s = summarise(rows)
        total = sum(b["appointments"] for b in s["bands"].values())
        self.assertEqual(total, s["rows"])
        for b in s["bands"].values():
            if b["observed_no_show_rate"] is not None:
                self.assertGreaterEqual(b["observed_no_show_rate"], 0.0)
                self.assertLessEqual(b["observed_no_show_rate"], 1.0)


if __name__ == "__main__":
    unittest.main()
