import pandas as pd


def validate(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Le DataFrame est vide")
    if df["time"].duplicated().any():
        raise ValueError("La colonne time contient des doublons")
    if (df["pm2_5"] < 0).any():
        raise ValueError("pm2_5 contient des valeurs négatives")
    if df["pm2_5"].isna().any():
        raise ValueError("pm2_5 contient des valeurs manquantes")
