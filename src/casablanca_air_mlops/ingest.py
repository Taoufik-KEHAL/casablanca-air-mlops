from pathlib import Path

import pandas as pd
import requests

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
RAW_PATH = Path("data/raw/air_quality.csv")


def fetch_air_quality(start_date: str, end_date: str) -> pd.DataFrame:
    params = {
        "latitude": 33.57,
        "longitude": -7.59,
        "hourly": "pm2_5,pm10",
        "start_date": start_date,
        "end_date": end_date,
        "timezone": "Africa/Casablanca",
    }
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()
    df = pd.DataFrame(response.json()["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    return df


if __name__ == "__main__":
    df = fetch_air_quality("2026-12-01", "2026-12-07")
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_PATH, index=False)
    print(df.head())
    print(df.shape)