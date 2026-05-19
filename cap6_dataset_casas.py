import pandas as pd
df = pd.read_csv('kc_house_data.csv')
print(df.head())
print(df.shape)
print(df.info())
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
print(df['date'].dtype)
print(df['date'].head())
print(df[df['date'].dt.year == 2015].shape[0])
