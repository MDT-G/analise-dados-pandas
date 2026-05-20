import pandas as pd
import sys

df = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\analise-dados-pandas\ex1.csv', header=None)#esse CSV não tem linha de cabeçalho, então não trata a primeira linha como nome de coluna". O Pandas cria nomes automáticos 0, 1, 2...
df2= pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\analise-dados-pandas\ex1.csv', names=['a','b','c','d','message'])#eu escolho o indice.
df3= pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\analise-dados-pandas\ex1.csv')#importa do jeito que ta.
#print(df)
#print(df2)
#print(df3)
names =['4','b','c','d', 'message']
df4= pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\analise-dados-pandas\ex1.csv', names=names, index_col='message')#names é o indice em cima da tabela enquanto index_col é o indice da coluna
#print(df4)
parsed = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\csv_mindex.csv',index_col=['key1','key2'])
#print(parsed)
result = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex3.txt', sep='\s+')#qualquer quantidade de espaços em branco". Alguns arquivos de texto separam colunas com espaços em vez de vírgula — o \s+ lida com isso.
#print(result)
nose = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex4.csv', skiprows=[0,2,3])#pular linhas
#print(nose)
result2 = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex5.csv', na_values=['NULL'])#ele le onde tem o null e transforma em Nan = not a number
#print(pd.isna(result2))#mostra valores ausentes.
#print(result2)
result3 = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex5.csv', keep_default_na=False)
#print(pd.isna(result3))
#print(result3)
result4 = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex5.csv', keep_default_na=False, na_values=['NA'])
#print(result4)
sentinels = {'message': ['foo', 'NA'],'something':['two']}#defino quais valores são NA?
result5 = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex5.csv', na_values=sentinels, keep_default_na=False)
#print(result5)
data = pd.read_csv(r'C:\Users\giova\Desktop\SINAPI\ex5.csv')
data.to_csv('out.csv')
data.to_csv(sys.stdout, sep='|')#separador que eu quero
data.to_csv(sys.stdout, na_rep='NULL')#valor ausente e como eu quero que apareça
data.to_csv(sys.stdout, index=False, header=False)#sem cabeçalho e nem indice
data.to_csv(sys.stdout, index=False, columns=['a','b','c'])#so valores da coluna tal