import pandas as pd

df = pd.read_csv('kc_house_data.csv')
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year

# Insight 1: preço médio estável entre 2014 e 2015, variação de menos de 0.5%
print(df.groupby('year')['price'].mean().round(0))

# Insight 2: casas com vista para água custam ~3x mais (531k vs 1.66M)
print(df.groupby('waterfront')['price'].mean().round(0))

# Insight 3: CEP 98039 é o mais caro com média de $2.16M — mais de $1.2M acima do 5º colocado
print(df.groupby('zipcode')['price'].mean().sort_values(ascending=False).head(5).round(0))