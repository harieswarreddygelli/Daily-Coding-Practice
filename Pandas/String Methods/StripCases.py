import pandas as pd


# Remove Whitespaces (strip(), lstrip(), rstrip())
df = pd.DataFrame({'Text': ['  hello  ', ' world  ', '  python']})

df['strip'] = df['Text'].str.strip()    # Remove leading and trailing spaces
df['lstrip'] = df['Text'].str.lstrip()  # Remove leading spaces
df['rstrip'] = df['Text'].str.rstrip()  # Remove trailing spaces

print(df)




