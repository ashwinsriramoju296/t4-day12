"""Kuwait private clinic no-show risk scorecard (simulated client deployment).

Real data: Kaggle "Medical Appointment No Shows" (joniarroba/noshowappointments),
CC BY-NC-SA 4.0, 110,527 rows. data/appointments_sample.csv holds the first 120 real rows.
The clinic, the country rollout and every revenue figure are a simulation.
No real clinic or patient is named.
"""
import csv
import os
from datetime import date

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "appointments_sample.csv")


def _parse_day(value):
    return date.fromisoformat(value[:10])


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            scheduled = _parse_day(r["ScheduledDay"])
            appointment = _parse_day(r["AppointmentDay"])
            rows.append({
                "patient_id": r["PatientId"],
                "appointment_id": r["AppointmentID"],
                "gender": r["Gender"],
                "scheduled_day": scheduled.isoformat(),
                "appointment_day": appointment.isoformat(),
                "lead_days": (appointment - scheduled).days,
                "age": int(r["Age"]),
                "neighbourhood": r["Neighbourhood"],
                "scholarship": int(r["Scholarship"]),
                "hypertension": int(r["Hipertension"]),
                "diabetes": int(r["Diabetes"]),
                "alcoholism": int(r["Alcoholism"]),
                "handicap": int(r["Handcap"]),
                "sms_received": int(r["SMS_received"]),
                "no_show": r["No-show"].strip() == "Yes",
            })
    return rows


def score_appointment(row):
    """Transparent rule scorecard.

    Points are stated planning assumptions, not a fitted model. No accuracy is claimed.
    """
    points = 0
    reasons = []
    lead = row["lead_days"]
    if lead > 30:
        points += 2
        reasons.append("booked more than 30 days ahead")
    elif lead > 7:
        points += 1
        reasons.append("booked 8 to 30 days ahead")
    if row["age"] < 25:
        points += 2
        reasons.append("patient under 25")
    elif row["age"] >= 65:
        points += 1
        reasons.append("patient 65 or older")
    if row["scholarship"] == 1:
        points += 1
        reasons.append("scholarship registered")
    if row["sms_received"] == 0:
        points += 1
        reasons.append("no SMS confirmation on file")
    if row["alcoholism"] == 1:
        points += 1
        reasons.append("alcohol use flag on file")
    if points >= 4:
        band = "HIGH"
    elif points >= 2:
        band = "MEDIUM"
    else:
        band = "LOW"
    return {"appointment_id": row["appointment_id"], "points": points, "band": band, "reasons": reasons}


def summarise(rows):
    """Observed no-show rates by band. These are counts from the real sample, not model scores."""
    scored = [(row, score_appointment(row)) for row in rows]
    total = len(scored)
    no_show = sum(1 for row, _ in scored if row["no_show"])
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        subset = [row for row, s in scored if s["band"] == name]
        observed = sum(1 for row in subset if row["no_show"])
        bands[name] = {
            "appointments": len(subset),
            "observed_no_shows": observed,
            "observed_no_show_rate": round(observed / len(subset), 4) if subset else None,
        }
    return {
        "deployment": "kuwait-clinic-noshow",
        "dataset": "Kaggle Medical Appointment No Shows (joniarroba/noshowappointments)",
        "rows": total,
        "observed_no_shows": no_show,
        "observed_no_show_rate": round(no_show / total, 4) if total else 0.0,
        "mean_lead_days": round(sum(row["lead_days"] for row in rows) / total, 2) if total else 0.0,
        "bands": bands,
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarise(rows))
