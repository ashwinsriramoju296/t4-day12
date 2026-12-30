# Deployment 2: Bahrain - Rooftop Solar EPC Contractor O&M Team (simulated client)

Archetype: a Bahrain rooftop solar EPC contractor O&M team. Country: Bahrain.
Primary industry: 7 Renewable Energy. Fusion: 9 Energy Storage / Transmission. Shared buyer: the facilities energy manager who signs the O&M contract and owns the battery decision.

Status: simulated client deployment. Real public data, no real firm named, no invented metric.

## Saved skill applied

`agency-agents` - specialist agent `engineering-data-engineer` (ingest, reference assumptions and checksum-verified sample).

## Thinking skills (5)

1. Systems thinking
2. Constraint-based prioritization
3. Trade-off analysis
4. Data-driven inference
5. Decision

## Key insight

A rooftop solar O&M team does not need a perfect forecast first. It needs a daily yield index from real irradiance data, with surplus and deficit days marked against a stated reference load.

## Decision taken

Ship a daily yield index from the Open-Meteo ERA5 archive for Manama, using stated reference assumptions (5 kWp, 0.80 performance ratio, 18 kWh daily load), and flag low-yield days for site visits.

## Risk killed

Risk R12-2: stale or irreproducible solar data. Killed by a checksum-verified committed real sample, a fixed API call in SOURCE.txt, and a Neon run log row. Sub-service ID: `NEON_GET_PROJECT_CONNECTION_URI`.

## MCPs used

GitHub, Neon, Notion, Google Sheets, Tavily, Linear, Jira, Slack.

## Channel by media type

- Text / email: direct email to facilities energy managers and EPC O&M leads in Bahrain.
- Event: Bahrain solar and energy expo referral, one printed one-pager.
- Live demo: Neon run log plus local `/summary` endpoint on port 8022.

## Dataset (real, cited)

Open-Meteo Historical Weather API (ERA5 reanalysis, ECMWF / Copernicus Climate Change Service), CC BY 4.0.
URL: https://open-meteo.com/en/docs/historical-weather-api
Sample: `data/manama_solar_2025-11.csv` (30 real daily rows, Manama grid point 26.19N 50.53E, 1 to 30 November 2025).
Attribution: Weather data by Open-Meteo.com (CC BY 4.0), based on ERA5 reanalysis by the Copernicus Climate Change Service, ECMWF.

## Scope and data path

CSV sample -> `src/yield_model.py` load_rows -> day_metrics (MJ/m2 to kWh/m2, specific yield, array kWh) -> battery_hint -> summarise -> `/summary` and Neon `deployment_runs`.

## Go-live check

- `python3 -m unittest discover -s tests` returns OK (7 tests).
- `python3 src/demo_server.py --port 8022` serves `/health` and `/summary`.
- Neon `deployment_runs` has a row for `bahrain-solar-yield`.

## Expansion and revenue plan

- Buyer: facilities energy manager at commercial buildings and EPC O&M leads in Bahrain.
- Channel: Bahrain solar and energy expo booth referral plus direct email to facilities managers.
- Phase 1: daily yield index and low-yield visit list for one reference array.
- Phase 2: add battery charge and discharge windows, then multi-site portfolio view.
- List price (BHD): BHD 1,800 setup + BHD 450 per month. 90-day proof: BHD 3,150.

## FDC creative asset reference

FDC-127 Day 12 piece S070: "A Teaser for a Renewable Energy Buyer" (Primary 7 Renewable Energy, country Bahrain). Tied to this deployment by industry 7 and country.

## Files

- `src/yield_model.py`, `src/demo_server.py`, `src/neon_sync.py`
- `tests/test_model.py`, `tests/test_demo.py`
- `data/manama_solar_2025-11.csv`, `data/SOURCE.txt`
- `run_log.txt`
