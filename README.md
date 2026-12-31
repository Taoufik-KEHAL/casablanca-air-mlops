# casablanca-air-mlops

Daily PM2.5 forecasting for Casablanca, built as an end-to-end MLOps project.

**Goal:** predict tomorrow's average PM2.5 level, with a pipeline that updates itself every day.

## Status

- [x] Ingest and validate hourly data, from January 2024 to yesterday
- [x] Daily features and a model that beats the "tomorrow = today" baseline
- [ ] Data and model versioning with DVC and Backblaze B2
- [ ] Daily automated run with GitHub Actions
- [ ] Forecast API with FastAPI and Docker

Progress is tracked in the [issues](https://github.com/Taoufik-KEHAL/casablanca-air-mlops/issues).

## Data

Hourly PM2.5 and PM10 from the [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api).
These are estimates from the CAMS atmospheric model, not sensor readings.

The pipeline stops before saving if the data is empty, or if it contains duplicated timestamps, negative values or missing values.

## Run it

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Taoufik-KEHAL/casablanca-air-mlops.git
cd casablanca-air-mlops
uv sync
uv run pytest
uv run python -m casablanca_air_mlops.ingest
```

## Author

Taoufik Kehal · [LinkedIn](https://www.linkedin.com/in/taoufik-kehal)
