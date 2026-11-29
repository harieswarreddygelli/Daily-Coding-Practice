import pandas as pd

# Create two sample DataFrames
df1 = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6]
})

df2 = pd.DataFrame({
    'A': [7, 8, 9],
    'B': [10, 11, 12]
})  

# Concatenate the DataFrames vertically (row-wise)
result_vertical = pd.concat([df1, df2], axis=0)

# Concatenate the DataFrames horizontally (column-wise)
result_horizontal = pd.concat([df1, df2], axis=1)

# Display the results
print("Vertical Concatenation:\n")    
print(result_vertical)
print("\nHorizontal Concatenation:\n")
print(result_horizontal)