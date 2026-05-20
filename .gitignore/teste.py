import pandas as pd
import numpy as np
from pandas import Series,DataFrame

vendas = {
    'Janeiro': 15000,
    'Fevereiro': 22000,
    'Março': 18000,
    'Abril': 9000
}
#transformando em Series e colocando o mes de maio mesmo em nan.
vendas_pandas = pd.Series(vendas, index=['Janeiro','Fevereiro','Março','Abril','Maio'])
print(vendas_pandas)
#mostrando as vendas maiores que 14000
print(vendas_pandas[vendas_pandas > 14000])#esse pula os resultados nan.
print(vendas_pandas.dropna()[vendas_pandas.dropna() > 14000])#esse é melhor
#mutiplicando tudo por 1.1(reajuste de 10%)
mutiplicado = vendas_pandas * 1.1
print(mutiplicado)
print(pd.isna(vendas_pandas))



#vendas_pandas2 = pd.DataFrame(vendas_pandas)#só consigo transformar em dataframe se ja tiver em series.





