import pandas as pd
from sklearn.ensemble import RandomForestRegressor

from casablanca_air_mlops.features import build_features

COLUMNS = ["pm25_today", "pm25_yesterday", "pm25_evening"]

if __name__ == "__main__":
    # 1. charger le CSV dans raw, puis construire features
    raw = pd.read_csv("data/raw/air_quality.csv", parse_dates=["time"])
    features = build_features(raw)
    # 2. couper : train jusqu'à 2025, test à partir de 2026
    train = features[features.index.year < 2026]
    test = features[features.index.year >= 2026]
    # 3. séparer X et y
    X_train = train[COLUMNS]
    y_train = train["target"]
    X_test = test[COLUMNS]
    y_test = test["target"]
     # 4. la référence : demain = aujourd'hui, mesurée sur test
    baseline_mae = (X_test["pm25_today"] - y_test).abs().mean()
    # 5. le modèle : créer, apprendre, prédire, mesurer
    model = RandomForestRegressor(n_estimators=300, min_samples_leaf=5, random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    model_mae = (predictions - y_test).abs().mean()

    # 6. afficher les résultats
    print(f"baseline MAE: {baseline_mae:.2f}")
    print(f"model MAE: {model_mae:.2f}")