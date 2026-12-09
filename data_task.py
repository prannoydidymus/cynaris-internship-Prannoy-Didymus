import pandas as pd
import numpy as np
import matplotlib.pylab as plt
import seaborn as sns

plt.style.use('ggplot')

df = pd.read_csv('information_clear_1000.csv')

#Describe
df1 = df.describe()
print(df1)

#Info
df2 = df.info()
print(df2)

#Null and its sum 
df3 = df.isnull().sum()
print(df3)

#Histogram

df4 = df['A'].plot(kind = 'hist',bins = 20,title = 'Distribution of A')
df4.set_xlabel('Data')
df4.set_ylabel('Frequency')
plt.show()

#heatmap
df5 = df[['A','B','E','H','I']].dropna().corr()
sns.heatmap(df5,annot = True)
plt.title('Correlation Heatmap')
plt.show()

#Top 10 values
df6 = df['A'].value_counts().head(10).plot(kind = 'barh',title = 'Top 10 values of A')
df6.set_xlabel('Data')
df6.set_ylabel('Frequency')
plt.show()

