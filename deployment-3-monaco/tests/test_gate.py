import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from weather_gate import load_rows, gate, summarise, _longest_block


def row(cloud=10, precip=0.0, wind=5.0, gust=10.0, time="2025-11-01T09:00"):
    return {"time": time, "date": time[:10], "hour": int(time[11:13]),
            "cloud_cover_pct": cloud, "precipitation_mm": precip,
            "wind_kmh": wind, "gust_kmh": gust}


class TestGate(unittest.TestCase):
    def test_load_rows(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "nice_weather_2025-11.csv")
        rows = load_rows(path)
        self.assertEqual(len(rows), 120)
        self.assertEqual(rows[0]["time"], "2025-11-01T00:00")
        self.assertEqual(rows[0]["cloud_cover_pct"], 100)
        self.assertEqual(sum(1 for r in rows if r["precipitation_mm"] > 0), 8)

    def test_no_go_on_cloud(self):
        g = gate(row(cloud=90))
        self.assertEqual(g["status"], "NO_GO")
        self.assertTrue(any("cloud cover" in r for r in g["reasons"]))

    def test_no_go_on_precip(self):
        g = gate(row(cloud=40, precip=1.0))
        self.assertEqual(g["status"], "NO_GO")

    def test_go_on_calm_clear(self):
        g = gate(row())
        self.assertEqual(g["status"], "GO")

    def test_caution_between(self):
        g = gate(row(cloud=70))
        self.assertEqual(g["status"], "CAUTION")
        self.assertTrue(len(g["reasons"]) > 0)

    def test_summary_counts(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "nice_weather_2025-11.csv")
        rows = load_rows(path)
        s = summarise(rows)
        c = s["hours_by_status"]
        self.assertEqual(s["rows"], 120)
        self.assertEqual(c["GO"] + c["CAUTION"] + c["NO_GO"], 120)
        self.assertEqual(s["days"], 5)
        self.assertEqual(len(s["days_detail"]), 5)
        self.assertIn("not official", s["note"])

    def test_longest_block(self):
        gates = [
            {"status": "NO_GO", "time": "2025-11-01T08:00"},
            {"status": "GO", "time": "2025-11-01T09:00"},
            {"status": "GO", "time": "2025-11-01T10:00"},
            {"status": "CAUTION", "time": "2025-11-01T11:00"},
            {"status": "GO", "time": "2025-11-01T12:00"},
        ]
        b = _longest_block(gates)
        self.assertEqual(b["start"], "2025-11-01T09:00")
        self.assertEqual(b["hours"], 2)


if __name__ == "__main__":
    unittest.main()
