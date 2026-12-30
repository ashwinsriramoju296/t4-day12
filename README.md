# Track 4 Day 12 - AI-First FDAIPM deployment proofs (2026-12-30)

Three simulated client deployments. Each folder holds a deployment README, a working prototype (Python standard library only), a real cited data sample, and tests.

| # | Deployment | Country | Archetype (simulated) | Locked industry | Fusion | Price (list) |
|---|------------|---------|-----------------------|-----------------|--------|--------------|
| 1 | KUWAIT-CLINIC-NOSHOW | Kuwait | Kuwait private clinic group appointments desk | 57 Medical AI | 54 Growth / Revenue Analytics | KWD 2,000 setup + KWD 650 per month |
| 2 | BAHRAIN-SOLAR-YIELD | Bahrain | Bahrain rooftop solar EPC contractor O&M team | 7 Renewable Energy | 9 Energy Storage / Transmission | BHD 1,800 setup + BHD 450 per month |
| 3 | MONACO-HELI-VFR-GATE | Monaco | Monaco helicopter transfer / FBO operations desk | 28 Aviation Communication | 34 Earth Observation / GIS | EUR 2,400 per month |

Country cycle: day 11 closed on Finland (EU). This day continues the Kuwait, Bahrain, Monaco, EU rotation with Kuwait, Bahrain, Monaco.

## What is real and what is not

- No real client is named. Every deployment is labelled simulated. Archetypes are sector-only.
- No fake number is used. Every metric in the code and README is computed from the committed real data sample.
- Kuwait: real data from Kaggle "Medical Appointment No Shows" (joniarroba/noshowappointments, CC BY-NC-SA 4.0, 110,527 rows). `data/appointments_sample.csv` is the first 120 real rows. Licence is non-commercial, so the prototype is for evaluation only.
- Bahrain: real data from Open-Meteo Historical Weather API (ERA5 reanalysis, CC BY 4.0), Manama grid point, 30 daily rows for November 2025.
- Monaco: real data from Open-Meteo Historical Weather API (ERA5 reanalysis, CC BY 4.0), Nice Cote d'Azur grid point, 120 hourly rows for 1 to 5 November 2025. The weather gate is a planning proxy, not official aviation minima.
- Solar yield and battery figures use stated reference assumptions (5 kWp array, 0.80 performance ratio, 18 kWh daily load). They are not client numbers.
- Prices are proposed list prices for the deployment plan, not observed market prices.

## Run

Each folder runs on its own:

```bash
cd deployment-1-kuwait && python3 -m unittest discover -s tests
cd deployment-2-bahrain && python3 -m unittest discover -s tests
cd deployment-3-monaco && python3 -m unittest discover -s tests
```

Test counts: Kuwait 8, Bahrain 7, Monaco 8 (23 total).

Demo servers (stdlib only): `python3 src/demo_server.py --port 8021` (8022, 8023 for the others). Endpoints: `/health` and `/summary`.

## Neon

One Neon project for the day: `t4-day12` (project id `withered-fire-71772407`, branch `br-blue-unit-bmt6bygd`, database `neondb`). Tables:

- `deployments` - one row per deployment (id, country, primary_industry, fusion_industry, price, currency, buyer, channel, fdc_asset).
- `deployment_runs` - seeded run row per deployment from the first test run (deployment, rows_checked, payload JSONB).

Run sync: `DATABASE_URL=... python3 src/neon_sync.py` inside each folder.

## Saved skill

Skill applied: `agency-agents`. Specialist per piece is named in each deployment README.
