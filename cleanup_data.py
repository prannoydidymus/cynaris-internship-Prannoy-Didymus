import numpy as np
import pandas as pd

df = pd.read_csv('information_clear.csv')

#Drop rows with missing values
df1 = df.dropna(axis = 0,how = "any")
print(df1)

#Drop rows based on specific column
df2 = df.dropna(thresh=5, axis=0)
print(df2)

#Drop columns based on specific rows
df2 = df.dropna(thresh=5, axis=1)
print(df2)

#Fill missing values with a specific value

df3 = df.fillna(0)
print(df3)

#Fill with different values
df4 = df.fillna({'A' : 79,'B' : 81,'C' : 'Peach','D' : 'Keep', 'E' : 7.0,'F' : 'Some','G' : 'Other'})
print(df4)

#Drop full row duplicates

df5 = df.drop_duplicates()
print(df5)

#Drop duplicates based on one column
df6 = df.drop_duplicates(subset = ['C'])
print(df6)

#Replace one word to another
df7 = df.replace({'C': {'Apple' : 'Mango', 'Banana' : 'Orange'}})
print(df7)

#Type conversion
df8 = df['A'] = df['A'].astype('float32')
print(df8)

#Trim whitespace from string columns
df["F"][0],df["F"][1],df["F"][2],df["F"][3],df["F"][4],df["F"][5],df["F"][6],df["F"][7]

df9 = df["F"].str.strip()
print(df9)

#Mapping and replacing values
df['Rating'] = [1,2,3,1,2,3,3,1]
df10 = df['Rating_Label'] = df['Rating'].map({1: 'Poor', 2: 'Average', 3: 'Good'})
print(df10)

#Handling Outliners
df11 = df['I'].clip(lower = df['I'].quantile(0.25), upper = df['I'].quantile(0.75))