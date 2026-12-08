import pandas as pd 
df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
print(df)

#Head and tale
panda_file = pd.read_csv('india_population.csv')
print(panda_file.head(10))
print(panda_file.tail())

#shape
print(panda_file.shape)

#datatype
print(panda_file.dtypes)

#filter = used to filter the data based on some condition
filtered_data = panda_file[panda_file['Population'] > 1000000]
print(filtered_data)

#Groupby = used to group the data based on some column
grouped_data = panda_file.groupby('Country')['Population'].sum()
print(grouped_data)

#merge operation = merge two records together based on some common column
df1 = pd.DataFrame({'Country': ['India', 'China', 'Japan'], 'Capital': ['New Delhi', 'Beijing', 'Tokyo']})
merged_data = pd.merge(panda_file, df1, on='Country', how='inner')
print(merged_data)

df2 = panda_file.drop(index=panda_file.index[1])
print(df2)

#Insertion
panda_file['Date'] = '2026-12-08'
print(panda_file.head())

#to CSV

panda_file.to_csv(' india_population.csv', index=False)
