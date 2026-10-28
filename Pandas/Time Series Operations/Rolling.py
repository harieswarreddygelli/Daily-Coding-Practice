import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})

# 2-day rolling average
df["rolling_2d_avg"] = df["sales"].rolling(window=2).mean()
print(df[["sales", "rolling_2d_avg"]])
# Nov 01: sales=100, rolling_2d_avg=NaN   (only 1 value so far)
# Nov 02: sales=150, rolling_2d_avg=125.0 (avg of 100, 150)
# Nov 03: sales=120, rolling_2d_avg=135.0 (avg of 150, 120)
# Nov 04: sales=180, rolling_2d_avg=150.0 (avg of 120, 180)
