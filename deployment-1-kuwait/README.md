# Deployment 1: Kuwait - Private Clinic Group Appointments Desk (simulated client)

Archetype: a Kuwait private clinic group appointments desk. Country: Kuwait.
Primary industry: 57 Medical AI. Fusion: 54 Growth / Revenue Analytics. Shared buyer: the clinic operations director who owns both patient attendance and clinic revenue.

Status: simulated client deployment. Real public data, no real clinic or patient named, no invented metric.

## Saved skill applied

`agency-agents` - specialist agent `product-manager` (problem framing and delivery scope for the appointments desk).

## Thinking skills (5)

1. Problem framing
2. First-principles decomposition
3. Hypothesis testing
4. Metric design
5. Risk assessment

## Key insight

A clinic cannot buy a model that hides its reasons. It can act on a short scorecard that shows why an appointment is at risk and what the observed no-show rate is in the real data.

## Decision taken

Ship a transparent rule scorecard (six stated signals, three risk bands) and report only observed no-show rates from the real sample. Do not claim model accuracy.

## Risk killed

Risk R12-1: an invented accuracy number or a black-box model in a clinical workflow. Killed by ingesting a real public dataset and printing observed rates only. Sub-service ID: `KAGGLE_DOWNLOAD_DATASET`.

## MCPs used

GitHub, Kaggle, Neon, Notion, Google Sheets, Tavily, Linear, Jira, Slack.

## Channel by media type

- Text / direct message: LinkedIn and email to clinic operations directors in Kuwait.
- Document: one-page PDF brief built from the README.
- Live demo: Neon run log plus local `/summary` endpoint on port 8021.

## Dataset (real, cited)

Kaggle "Medical Appointment No Shows" by joniarroba, CC BY-NC-SA 4.0, 110,527 rows.
URL: https://www.kaggle.com/datasets/joniarroba/noshowappointments
Sample: `data/appointments_sample.csv` (first 120 real rows, header kept).
The licence is non-commercial, so the committed sample is for evaluation only. Production needs clinic-owned data.

## Scope and data path

CSV sample -> `src/score.py` load_rows -> score_appointment (points and reasons) -> summarise (observed rates by band) -> `src/demo_server.py` `/summary` and Neon `deployment_runs`.

## Go-live check

- `python3 -m unittest discover -s tests` returns OK (8 tests).
- `python3 src/demo_server.py --port 8021` serves `/health` and `/summary`.
- Neon `deployment_runs` has a row for `kuwait-clinic-noshow`.

## Expansion and revenue plan

- Buyer: clinic operations director (first clinic group, then dental and dermatology groups in Kuwait).
- Channel: LinkedIn direct message plus one-page PDF brief; Kuwait private hospital and clinic operations referral.
- Phase 1: band view and SMS follow-up list for one clinic.
- Phase 2: add flywheel for multi-branch scheduling and room utilisation.
- List price (KWD): KWD 2,000 setup + KWD 650 per month. 90-day proof: KWD 3,950.

## FDC creative asset reference

FDC-127 Day 12 piece S002: "Whitepaper on Model Drift for a Medical AI Buyer" (Primary 57 Medical AI, country Bahrain). Tied to this deployment by industry 57 and the same trust theme (show the drivers, not a hidden score).

## Files

- `src/score.py`, `src/demo_server.py`, `src/neon_sync.py`
- `tests/test_score.py`, `tests/test_demo.py`
- `data/appointments_sample.csv`, `data/SOURCE.txt`
- `run_log.txt`
