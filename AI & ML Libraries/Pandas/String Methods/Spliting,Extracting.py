import pandas as pd
# Splitting Strings (split(), rsplit())

df1= pd.DataFrame({'Text': ['apple,banana,grape', 'cat,dog,elephant']})

df1['split'] = df1['Text'].str.split(',')  # Splits into a list
print(df1)

# Extracting Substrings (extract())
df = pd.DataFrame({'Text': ['Order123', 'Ref456', 'ID789']})

df['digits'] = df['Text'].str.extract(r'(\d+)')  # Extract digits
print(df)