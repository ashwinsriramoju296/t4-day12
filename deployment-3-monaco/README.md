# Deployment 3: Monaco - Helicopter Transfer / FBO Operations Desk (simulated client)

Archetype: a Monaco helicopter transfer and FBO operations desk. Country: Monaco.
Primary industry: 28 Aviation Communication. Fusion: 34 Earth Observation / GIS. Shared buyer: the FBO duty manager who plans transfer windows and briefs pilots.

Status: simulated client deployment. Real public data, no real operator named, no invented metric.

## Saved skill applied

`agency-agents` - specialist agent `testing-reality-checker` (checks that the gate is not sold as official aviation minima and that every number comes from real rows).

## Thinking skills (5)

1. Domain immersion
2. Inversion
3. Second-order thinking
4. Expected value
5. Risk assessment

## Key insight

A transfer desk needs a weather window view, not a black-box go/no-go. A labelled proxy gate built on real hourly weather rows lets the duty manager plan around weather without claiming aviation authority.

## Decision taken

Ship an hourly GO / CAUTION / NO_GO proxy gate on Open-Meteo ERA5 hourly weather for Nice Cote d'Azur (the airport serving Monaco), with a longest GO block per day and an explicit note that it is not official aviation minima.

## Risk killed

Risk R12-3: overclaiming official aviation minima or a safety authority the prototype does not have. Killed by the explicit proxy label in code, summary and README, and by citing the source licence. Sub-service ID: `TAVILY_SEARCH`.

## MCPs used

GitHub, Neon, Notion, Google Sheets, Tavily, Linear, Jira, Slack.

## Channel by media type

- Text / email: direct email to FBO duty managers and helicopter transfer operators in Monaco.
- Meeting: one-pager handed over at a Monaco FBO operations meeting.
- Live demo: Neon run log plus local `/summary` endpoint on port 8023.

## Dataset (real, cited)

Open-Meteo Historical Weather API (ERA5 reanalysis, ECMWF / Copernicus Climate Change Service), CC BY 4.0.
URL: https://open-meteo.com/en/docs/historical-weather-api
Sample: `data/nice_weather_2025-11.csv` (first 120 real hourly rows, 1 to 5 November 2025, grid point 43.69N 7.19E).
Attribution: Weather data by Open-Meteo.com (CC BY 4.0), based on ERA5 reanalysis by the Copernicus Climate Change Service, ECMWF.

## Scope and data path

CSV sample -> `src/weather_gate.py` load_rows -> gate (proxy thresholds) -> summarise (hours by status, longest GO block per day) -> `/summary` and Neon `deployment_runs`.

## Go-live check

- `python3 -m unittest discover -s tests` returns OK (8 tests).
- `python3 src/demo_server.py --port 8023` serves `/health` and `/summary`.
- Neon `deployment_runs` has a row for `monaco-heli-vfr-gate`.

## Expansion and revenue plan

- Buyer: FBO duty manager and head of operations at Monaco helicopter transfer operators.
- Channel: direct email plus a face-to-face one-pager at a Monaco FBO operations meeting.
- Phase 1: hourly proxy gate and daily best window for one base.
- Phase 2: add slot and crew schedule view; then share the window view with partner FBOs.
- List price (EUR): EUR 2,400 per month, 90-day proof EUR 7,200. Setup included.

## FDC creative asset reference

FDC-127 Day 12 piece S091: "A Brand Story for a Aviation Communication Buyer" (Primary 28 Aviation Communication, country Spain). Tied to this deployment by industry 28.

## Files

- `src/weather_gate.py`, `src/demo_server.py`, `src/neon_sync.py`
- `tests/test_gate.py`, `tests/test_demo.py`
- `data/nice_weather_2025-11.csv`, `data/SOURCE.txt`
- `run_log.txt`
