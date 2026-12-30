import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from yield_model import load_rows, day_metrics, battery_hint, summarise, REFERENCE_KWP, REFERENCE_PR

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "manama_solar_2025-11.csv")


class TestModel(unittest.TestCase):
    def test_load_rows(self):
        rows = load_rows(DATA)
        self.assertEqual(len(rows), 30)
        self.assertEqual(rows[0]["date"], "2025-11-01")
        self.assertEqual(rows[-1]["date"], "2025-11-30")
        self.assertTrue(all(r["radiation_mj_m2"] > 0 for r in rows))

    def test_first_day_metrics(self):
        rows = load_rows(DATA)
        m = day_metrics(rows[0])
        expected_irr = 16.81 / 3.6
        self.assertAlmostEqual(m["irradiance_kwh_m2"], round(expected_irr, 3), places=3)
        self.assertAlmostEqual(m["specific_yield_kwh_per_kwp"], round(expected_irr * REFERENCE_PR, 3), places=3)
        self.assertAlmostEqual(m["array_kwh"], round(expected_irr * REFERENCE_PR * REFERENCE_KWP, 3), places=3)

    def test_yield_scales_with_radiation(self):
        low = {"date": "a", "radiation_mj_m2": 10.0, "temp_max_c": 25.0, "temp_min_c": 18.0}
        high = {"date": "b", "radiation_mj_m2": 18.0, "temp_max_c": 25.0, "temp_min_c": 18.0}
        self.assertLess(day_metrics(low)["array_kwh"], day_metrics(high)["array_kwh"])

    def test_pr_effect(self):
        row = {"date": "c", "radiation_mj_m2": 14.4, "temp_max_c": 25.0, "temp_min_c": 18.0}
        self.assertLess(day_metrics(row, pr=0.75)["array_kwh"], day_metrics(row, pr=0.85)["array_kwh"])

    def test_battery_hint(self):
        s = battery_hint(20.0, 18.0)
        self.assertEqual(s["state"], "surplus")
        self.assertEqual(s["net_kwh"], 2.0)
        d = battery_hint(15.0, 18.0)
        self.assertEqual(d["state"], "deficit")
        self.assertEqual(d["net_kwh"], -3.0)

    def test_summary(self):
        rows = load_rows(DATA)
        s = summarise(rows)
        self.assertEqual(s["deployment"], "bahrain-solar-yield")
        self.assertEqual(s["days"], 30)
        self.assertEqual(s["mean_radiation_mj_m2"], 15.849)
        self.assertEqual(s["best_day"]["date"], "2025-11-03")
        self.assertEqual(s["worst_day"]["date"], "2025-11-16")
        self.assertEqual(len(s["days_detail"]), 30)
        self.assertGreater(s["low_yield_days"].__len__(), 0)
        self.assertEqual(s["surplus_days"] + s["deficit_days"], 30)


if __name__ == "__main__":
    unittest.main()
