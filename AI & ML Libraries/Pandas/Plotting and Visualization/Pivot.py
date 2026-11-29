import pandas as pd

df = pd.DataFrame({
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    "region": ["North", "North", "South", "South", "North", "South"],
    "category": ["Books", "Games", "Books", "Games", "Books", "Games"],
    "sales": [120, 200, 90, 240, 150, 210],
    "customers": [20, 35, 15, 40, 25, 38],
})


# Average sales by category (rows) and region (columns), plotted as bars
pivot = df.pivot_table(values="sales", index="category", columns="region", aggfunc="mean")
pivot.plot(kind="bar", title="Average Sales by Category and Region")