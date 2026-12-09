import pandas as pd
import numpy as np
import matplotlib.pylab as plt
import seaborn as sns
plt.style.use('ggplot')
# pd.set_option('max_columns',200)

df = pd.read_csv('information_clear_1000.csv')

print(df.shape)
print(df.head(10))
print(df.tail())
print(df.dtypes)
print(df.describe())
print(df.columns)

#Drop

print(df.drop('B',axis = 1))

df1 = df.drop('B',axis = 1).copy()
print(df1)

#Rename
df = df.rename(columns = {'A' : 'a'})
print(df.columns)

#Missing values

print(df.isna().sum())


#duplicated
print(df.loc[df.duplicated()])

df = df.loc[~df.duplicated(subset = ['C','D','F','G','H','I'])].reset_index(drop = True)
print(df.shape)

#Value counts
print(df['a'].value_counts())

#graph
df3 = df['a'].value_counts().head(10).plot(kind = 'bar',title='Information')
