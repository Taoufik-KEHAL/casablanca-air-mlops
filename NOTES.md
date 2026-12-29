# Project notes

A short log of results, decisions and problems. Newest first.

## 2026-12-29: first model

Goal: predict tomorrow's mean PM2.5. Trained on 2024-2025 (730 days), tested on 2026 (361 days).

| Approach | MAE on 2026 (µg/m³) |
|---|---|
| Baseline: tomorrow = today | 3.47 |
| Random Forest: today + yesterday | 3.79 |
| Random Forest: today + yesterday + evening mean | 3.23 (to be confirmed by `train.py`) |

**What I learned**

- The first model lost to the baseline. Its two inputs carried almost the same information as the simple rule.
- PM2.5 rose sharply in the evening on the days I looked at (25 and 28 December). The daily mean hides this, so I added the mean from 18:00 onwards. The model then beat the baseline by about 7%.
- The baseline must be measured on the same period as the model: 3.38 over all three years, but 3.47 on 2026.

**Decisions**

- Split by time, not at random: a random split would let the model learn from the future.
- `resample("D")` instead of `groupby`: a missing day stays visible as `NaN`.
- The evening mean is only known at the end of the day, so the daily run must start after midnight.

**Problems solved**

- A test kept failing on code I had already fixed: the file was not saved. Fix: turn on Auto Save.

## 2026-12-26: data ingestion

- Source: Open-Meteo Air Quality API, hourly, from January 2024 to yesterday.
- The history stops at yesterday on purpose: for later hours, the API returns forecasts, not past values.
- Bad data raises an error before anything is saved: empty, duplicated, negative or missing values.
- One commit contained an empty test file, because the file was not saved. `no tests ran` was the warning sign.

## Next

- `train.py`: reproduce the scores with one command, then close issue #2.
- Tune on a validation period, not on 2026, to keep the test honest.
