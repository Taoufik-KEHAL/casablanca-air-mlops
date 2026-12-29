import pandas as pd


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    # 1. daily : la moyenne de pm2_5 par jour
    daily = df.resample("D", on="time")["pm2_5"].mean()
    evening = df[df["time"].dt.hour >= 18].resample("D", on="time")["pm2_5"].mean()
    # 2. features : le tableau à 3 colonnes
    features = pd.DataFrame({
        "pm25_today": daily,
        "pm25_evening": evening,
        "pm25_yesterday": daily.shift(1),
        "target": daily.shift(-1)
    })
    # 3. renvoyer features sans les lignes incomplètes
    return features.dropna()

if __name__ == "__main__":
    raw = pd.read_csv("data/raw/air_quality.csv", parse_dates=["time"])
    features = build_features(raw)
    print(features.tail(3))
    print(len(features))