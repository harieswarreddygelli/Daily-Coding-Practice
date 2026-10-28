import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})


# Total sales for each 2-day period
two_day_sales = df["sales"].resample("2D").sum()
print(two_day_sales)
# 2026-11-01 -> 250 (100 + 150)
# 2026-11-03 -> 300 (120 + 180)