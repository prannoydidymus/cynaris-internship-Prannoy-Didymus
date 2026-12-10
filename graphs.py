import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd 
import numpy as np

print(sns.__file__)
print(sns.__version__)
print(hasattr(sns, 'heatmap'))

df = pd.read_csv('information_clear_1000.csv')

#Histogram
df1 = df['B'].plot(kind = 'hist',bins = 20,title = 'Distribution of B')
df1.set_xlabel('Data')
df1.set_ylabel('Frequency')
plt.show()

#heatmap
df2 = df[['A','B','E','H','I']].dropna().corr()
sns.heatmap(df2,annot = True,cmap = 'coolwarm',fmt = '.2f')
plt.title('Mean values')
plt.show()

#bargrapg

df3 = df['B'].value_counts().head(10).plot(kind = 'barh',title = 'Top 10 values of B')
df3.set_xlabel('Data')
df3.set_ylabel('Frequency')
plt.show()

#plot

t = np.arange(0.,5.,0.2)
plt.plot(t,t,'r--',t,t**2,'bs',t,t**3,'g^')
plt.show()

#Timeseries plot

values = np.cumsum(np.random.randn(1000))
plt.plot(values)