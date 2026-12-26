import pandas as pd
import pytest

from casablanca_air_mlops.validate import validate


def make_df(times, values):
    return pd.DataFrame({"time": pd.to_datetime(times), "pm2_5": values})


def test_valid_data_is_accepted():
    df = make_df(["2026-12-01 00:00", "2026-12-01 01:00"], [12.0, 15.0])
    validate(df)


def test_empty_data_is_rejected():
    df = make_df([], [])
    with pytest.raises(ValueError, match="vide"):
        validate(df)


def test_duplicate_time_is_rejected():
    df = make_df(["2026-12-01 00:00", "2026-12-01 00:00"], [12.0, 15.0])
    with pytest.raises(ValueError, match="doublons"):
        validate(df)


def test_negative_pm25_is_rejected():
    df = make_df(["2026-12-01 00:00", "2026-12-01 01:00"], [12.0, -5.0])
    with pytest.raises(ValueError, match="négatives"):
        validate(df)


def test_missing_pm25_is_rejected():
    df = make_df(["2026-12-01 00:00", "2026-12-01 01:00"], [12.0, None])
    with pytest.raises(ValueError, match="manquantes"):
        validate(df)