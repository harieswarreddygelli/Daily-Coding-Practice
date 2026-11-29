import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})


df["running_total"] = df["sales"].expanding().sum()
print(df[["sales", "running_total"]])
# Nov 01: sales=100, running_total=100.0
# Nov 02: sales=150, running_total=250.0 (100 + 150)
# Nov 03: sales=120, running_total=370.0 (100 + 150 + 120)
# Nov 04: sales=180, running_total=550.0 (100 + 150 + 120 + 180)
