import pandas as pd

from casablanca_air_mlops.features import build_features


def test_features_for_the_middle_day():
    df = pd.DataFrame({
        "time": pd.to_datetime(["2026-12-01", "2026-12-02", "2026-12-03"]),
        "pm2_5": [10.0, 20.0, 30.0],
    })
    features = build_features(df)
    # à toi : 4 assert
    assert len(features) == 1
    assert features.iloc[0]["pm25_today"] == 20.0
    assert features.iloc[0]["pm25_yesterday"] == 10.0
    assert features.iloc[0]["target"] == 30.0