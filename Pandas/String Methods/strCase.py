import pandas as pd

df = pd.DataFrame({
    'Text' : ['HeLLo','WorLD','pYthoN']
})

df['LowerCase'] = df['Text'].str.lower()

df['UpperCase'] = df['Text'].str.upper()

df['TitleCase'] = df['Text'].str.title()

df['Capitalize'] = df['Text'].str.capitalize()

df['SwapCase'] = df['Text'].str.swapcase()

df['Length'] = df['Text'].str.len()

# Display the DataFrame with the new columns
print(df)