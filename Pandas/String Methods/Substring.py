import pandas as pd

df = pd.DataFrame({'Text': ['Hello', 'WORLD', 'pYtHoN']})


# Check for Substring (contains())
df['has_py'] = df['Text'].str.contains('Py', case=False)  # Case insensitive
print(df)

#  Replace Substrings (replace())
df['replace_o'] = df['Text'].str.replace('o', '0')  # Replace 'o' with '0'
print(df)