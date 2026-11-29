import pandas as pd

df = pd.DataFrame({
    "date_str": ["2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04"],
    "sales": [100, 150, 120, 180],
})

df["date"] = pd.to_datetime(df["date_str"])
df = df.set_index("date")  # Put dates on the index for time-series operations
print(df["sales"])