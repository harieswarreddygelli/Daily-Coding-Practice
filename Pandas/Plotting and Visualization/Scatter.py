import pandas as pd

df = pd.DataFrame({
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    "region": ["North", "North", "South", "South", "North", "South"],
    "category": ["Books", "Games", "Books", "Games", "Books", "Games"],
    "sales": [120, 200, 90, 240, 150, 210],
    "customers": [20, 35, 15, 40, 25, 38],
})

# Relationship between customers and sales
df.plot.scatter(x="customers", y="sales", title="Customers vs. Sales")