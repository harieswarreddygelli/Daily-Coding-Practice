import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})



df["yesterday_sales"] = df["sales"].shift(1)
print(df[["sales", "yesterday_sales"]])
# Nov 01: sales=100, yesterday_sales=NaN (no earlier day)
# Nov 02: sales=150, yesterday_sales=100
# Nov 03: sales=120, yesterday_sales=150
# Nov 04: sales=180, yesterday_sales=120