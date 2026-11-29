import pandas as pd

# Create two sample DataFrames
df1 = pd.DataFrame({
    'key': ['A', 'B', 'C', 'D'],
    'value1': [1, 2, 3, 4]
})  

df2 = pd.DataFrame({
    'key': ['B', 'D', 'E', 'F'],    
    'value2': [5, 6, 7, 8]
})
# Merge the DataFrames on the 'key' column using an inner join
result_inner = pd.merge(df1, df2, on='key', how='inner')
# Merge the DataFrames on the 'key' column using a left join
result_left = pd.merge(df1, df2, on='key', how='left')
# Merge the DataFrames on the 'key' column using a right join
result_right = pd.merge(df1, df2, on='key', how='right')
# Merge the DataFrames on the 'key' column using an outer join
result_outer = pd.merge(df1, df2, on='key', how='outer')
# Display the results

print("Inner Join:\n")
print(result_inner)
print("\nLeft Join:\n")
print(result_left)
print("\nRight Join:\n")
print(result_right)
print("\nOuter Join:\n")
print(result_outer)
