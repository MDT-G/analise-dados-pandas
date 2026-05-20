import pandas as pd

df = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\kc_house_data.csv')
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year

# Insight 1: preço médio estável entre 2014 e 2015, variação de menos de 0.5%
#print(df.groupby('year')['price'].mean().round(0))

# Insight 2: casas com vista para água custam ~3x mais (531k vs 1.66M)
#print(df.groupby('waterfront')['price'].mean().round(0))

# Insight 3: CEP 98039 é o mais caro com média de $2.16M — mais de $1.2M acima do 5º colocado
#print(df.groupby('zipcode')['price'].mean().sort_values(ascending=False).head(5).round(0))
#aqui eu quero só apartamento com valores acima de um milhao, depois pegue a coluna bedrooms e tira a media.
print(df[df['price'] > 1000000]['bedrooms'].mean())
#aqui eu quero que na coluna yr built, o value counts conte quantos tem e me mostra o mais comum, o head 1 mostra o primeiro.
print(df['yr_built'].value_counts().head(1))