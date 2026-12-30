"""Bahrain rooftop solar yield index (simulated client deployment).

Real data: Open-Meteo Historical Weather API (ERA5 reanalysis), CC BY 4.0,
daily shortwave radiation sum and air temperature for Manama, Bahrain,
1 to 30 November 2025. Sample committed as data/manama_solar_2025-11.csv.
The EPC client, the site and every price are a simulation.
"""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "manama_solar_2025-11.csv")

MJ_PER_KWH = 3.6
# Stated planning assumptions for the reference array, not a client number.
REFERENCE_PR = 0.80
REFERENCE_KWP = 5.0
REFERENCE_DAILY_LOAD_KWH = 18.0
LOW_YIELD_RATIO = 0.90


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append({
                "date": r["date"],
                "radiation_mj_m2": float(r["shortwave_radiation_sum_mj_m2"]),
                "temp_max_c": float(r["temperature_2m_max_c"]),
                "temp_min_c": float(r["temperature_2m_min_c"]),
            })
    return rows


def day_metrics(row, pr=REFERENCE_PR, kwp=REFERENCE_KWP):
    irradiance_kwh_m2 = row["radiation_mj_m2"] / MJ_PER_KWH
    specific_kwh_per_kwp = irradiance_kwh_m2 * pr
    array_kwh = specific_kwh_per_kwp * kwp
    return {
        "date": row["date"],
        "irradiance_kwh_m2": round(irradiance_kwh_m2, 3),
        "specific_yield_kwh_per_kwp": round(specific_kwh_per_kwp, 3),
        "array_kwh": round(array_kwh, 3),
        "temp_max_c": row["temp_max_c"],
    }


def battery_hint(array_kwh, daily_load_kwh=REFERENCE_DAILY_LOAD_KWH):
    net = round(array_kwh - daily_load_kwh, 3)
    return {"state": "surplus" if net >= 0 else "deficit", "net_kwh": net}


def summarise(rows, pr=REFERENCE_PR, kwp=REFERENCE_KWP, daily_load_kwh=REFERENCE_DAILY_LOAD_KWH):
    metrics = [day_metrics(r, pr=pr, kwp=kwp) for r in rows]
    total = len(metrics)
    if total == 0:
        return {"deployment": "bahrain-solar-yield", "days": 0}
    mean_array = sum(m["array_kwh"] for m in metrics) / total
    low = [m["date"] for m in metrics if m["array_kwh"] < LOW_YIELD_RATIO * mean_array]
    hints = [battery_hint(m["array_kwh"], daily_load_kwh) for m in metrics]
    best = max(metrics, key=lambda m: m["array_kwh"])
    worst = min(metrics, key=lambda m: m["array_kwh"])
    return {
        "deployment": "bahrain-solar-yield",
        "dataset": "Open-Meteo ERA5 archive, Manama, November 2025",
        "days": total,
        "reference_kwp": kwp,
        "reference_pr": pr,
        "reference_daily_load_kwh": daily_load_kwh,
        "total_reference_kwh": round(sum(m["array_kwh"] for m in metrics), 3),
        "mean_reference_kwh": round(mean_array, 3),
        "mean_radiation_mj_m2": round(sum(r["radiation_mj_m2"] for r in rows) / total, 3),
        "best_day": {"date": best["date"], "array_kwh": best["array_kwh"]},
        "worst_day": {"date": worst["date"], "array_kwh": worst["array_kwh"]},
        "low_yield_days": low,
        "surplus_days": sum(1 for h in hints if h["state"] == "surplus"),
        "deficit_days": sum(1 for h in hints if h["state"] == "deficit"),
        "days_detail": metrics,
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "days")
    s = summarise(rows)
    print({k: v for k, v in s.items() if k != "days_detail"})
