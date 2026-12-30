"""Monaco helicopter transfer VFR weather gate (simulated client deployment).

Real data: Open-Meteo Historical Weather API (ERA5 reanalysis), CC BY 4.0,
hourly cloud cover, precipitation, wind speed and wind gusts for Nice Cote d'Azur
grid point (43.69N, 7.19E), the airport that serves Monaco, 1 to 5 November 2025.
Sample committed as data/nice_weather_2025-11.csv.

This is a planning proxy gate only. It is not an official aviation minima check
and must not be used as the operational go/no-go authority.
The FBO client archetype and every price are a simulation.
"""
import csv
import os
from collections import OrderedDict

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "nice_weather_2025-11.csv")

# Stated proxy thresholds (planning assumptions, not aviation minima).
NO_GO_CLOUD_PCT = 85
NO_GO_PRECIP_MM = 0.5
NO_GO_GUST_KMH = 55
NO_GO_WIND_KMH = 35
GO_CLOUD_PCT = 50
GO_WIND_KMH = 25
GO_GUST_KMH = 40


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append({
                "time": r["time"],
                "date": r["time"][:10],
                "hour": int(r["time"][11:13]),
                "cloud_cover_pct": int(float(r["cloud_cover_pct"])),
                "precipitation_mm": float(r["precipitation_mm"]),
                "wind_kmh": float(r["wind_speed_10m_kmh"]),
                "gust_kmh": float(r["wind_gusts_10m_kmh"]),
            })
    return rows


def gate(row):
    reasons = []
    if row["cloud_cover_pct"] >= NO_GO_CLOUD_PCT:
        reasons.append("cloud cover at or above %d%%" % NO_GO_CLOUD_PCT)
    if row["precipitation_mm"] > NO_GO_PRECIP_MM:
        reasons.append("precipitation above %.1f mm" % NO_GO_PRECIP_MM)
    if row["gust_kmh"] >= NO_GO_GUST_KMH:
        reasons.append("wind gust at or above %d km/h" % NO_GO_GUST_KMH)
    if row["wind_kmh"] >= NO_GO_WIND_KMH:
        reasons.append("wind speed at or above %d km/h" % NO_GO_WIND_KMH)
    if reasons:
        return {"time": row["time"], "status": "NO_GO", "reasons": reasons}
    if (row["cloud_cover_pct"] <= GO_CLOUD_PCT and row["precipitation_mm"] == 0.0
            and row["wind_kmh"] <= GO_WIND_KMH and row["gust_kmh"] <= GO_GUST_KMH):
        return {"time": row["time"], "status": "GO", "reasons": ["clear, dry and within wind proxy"]}
    caution = []
    if row["cloud_cover_pct"] > GO_CLOUD_PCT:
        caution.append("cloud cover above %d%%" % GO_CLOUD_PCT)
    if row["precipitation_mm"] > 0.0:
        caution.append("some precipitation")
    if row["wind_kmh"] > GO_WIND_KMH:
        caution.append("wind above %d km/h" % GO_WIND_KMH)
    if row["gust_kmh"] > GO_GUST_KMH:
        caution.append("gust above %d km/h" % GO_GUST_KMH)
    return {"time": row["time"], "status": "CAUTION", "reasons": caution}


def _longest_block(gates):
    best = None
    current = []
    for g in gates:
        if g["status"] == "GO":
            current.append(g["time"])
            if best is None or len(current) > len(best):
                best = list(current)
        else:
            current = []
    if not best:
        return None
    return {"start": best[0], "end_hour": int(best[-1][11:13]), "hours": len(best)}


def summarise(rows):
    by_day = OrderedDict()
    counts = {"GO": 0, "CAUTION": 0, "NO_GO": 0}
    for row in rows:
        g = gate(row)
        counts[g["status"]] += 1
        by_day.setdefault(row["date"], []).append(g)
    days = []
    for date, gates in by_day.items():
        day_counts = {"GO": 0, "CAUTION": 0, "NO_GO": 0}
        for g in gates:
            day_counts[g["status"]] += 1
        days.append({
            "date": date,
            "GO": day_counts["GO"],
            "CAUTION": day_counts["CAUTION"],
            "NO_GO": day_counts["NO_GO"],
            "best_go_block": _longest_block(gates),
        })
    return {
        "deployment": "monaco-heli-vfr-gate",
        "dataset": "Open-Meteo ERA5 archive, Nice Cote d'Azur grid point, November 2025",
        "rows": len(rows),
        "hours_by_status": counts,
        "days": len(days),
        "days_detail": days,
        "note": "Planning proxy only, not official aviation minima.",
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "hours")
    s = summarise(rows)
    print({k: v for k, v in s.items() if k != "days_detail"})
