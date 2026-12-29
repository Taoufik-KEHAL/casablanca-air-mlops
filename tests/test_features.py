import pandas as pd

from casablanca_air_mlops.features import build_features


def test_features_for_the_middle_day():
    df = pd.DataFrame({
        "time": pd.to_datetime([
            "2026-12-01 20:00",
            "2026-12-02 08:00",
            "2026-12-02 20:00",
            "2026-12-03 20:00",
        ]),
        "pm2_5": [10.0, 10.0, 30.0, 30.0],
    })
    features = build_features(df)
    
    assert len(features) == 1
    assert features.iloc[0]["pm25_today"] == 20.0
    assert features.iloc[0]["pm25_evening"] == 30.0
    assert features.iloc[0]["pm25_yesterday"] == 10.0
    assert features.iloc[0]["target"] == 30.0