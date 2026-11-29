import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})

df["change_from_yesterday"] = df["sales"].diff()
print(df[["sales", "change_from_yesterday"]])
# Nov 01: sales=100, change=NaN
# Nov 02: sales=150, change=+50.0  (150 - 100)
# Nov 03: sales=120, change=-30.0  (120 - 150)
# Nov 04: sales=180, change=+60.0  (180 - 120)
