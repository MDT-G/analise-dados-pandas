import pandas as pd
import numpy as np
from pandas import Series,DataFrame


obj = pd.Series([4,7,-5,3])#pd series seria tipo uma lista no pandas?
obj.array#lista oque tem dentro
obj.index#fala onde começa e onde termina
#print(obj.index)

obj2 = pd.Series([14,10,20,20], index = ['c', 'a', 'c', 'd'])#acho que é tipo definindo uma lista, e o index é tipo listando sabe.
print(obj2.index)
print(obj2)
print(obj2['a'])
obj2['d'] = 13
print(obj2['d'])
print(obj2[obj2 > 14])
print(obj2 * 2)
print(np.exp(obj2))#calcula o exponencial de Euler (e ≈ 2,718) elevado a cada valor.
print('b' in obj2)#tem b no obj2?
print('d' in obj2)#tem d no obj2?

sdata = {'Ohio': 35000, 'Texas': 71000,'Oregon': 16000, 'Utah': 5000}#dicionario
obj3 = pd.Series(sdata)#vira series que é so uma coluna 
print(obj3)
print(obj3.to_dict())#transforma denovo em dicionario

states = ['California', 'Ohio', 'Oregon', 'Texas']#aqui eu peguei oque estava em sdata e formatei? Nan = Not a Number
obj4 = pd.Series(sdata, index=states)#dizendo ao pandas quais chaves do funcionario quero e em que ordem
print(obj4)

print(pd.isna(obj4))#ISNA É is not a number? não tem um numero? is null? qualquer valor vazio.
print(pd.notna(obj4))#NOTNA É tem um numero? ao contrario do ISNA.
print(obj3 + obj4)#soma os 2 

obj4.name = 'population'#dando nome pro objeto 4
obj4.index.name = 'state'# nome a tabela(a cima dos indices)
print(obj4)

obj.index = ['Bob', 'Steve','Jeff','Ryan']#index se eu não me engano é a coluna da esquerda cara.
print(obj)

data = {'state':['Ohio', 'Ohio', 'Ohio','Nevada','Nevada','Nevada'],#definindo o dicionario
        'year': [2000,2001,2002,2001,2002,2003],#definindo o dicionario
        'pop' : [1.5,1.7,3.6,2.4,2.9,3.2]#definindo o dicionario
}
frame = pd.DataFrame(data)#transformando em data frame o data
print(frame)
frame.index.name = 'index'
print(frame)

print(frame.head())#seleciona as 5 primeiras linhas
print(frame.tail())#retorna as 5 ultimas linhas
print(pd.DataFrame(data, columns=['year', 'state', 'pop']))#aqui eu altero a forma que as colunas são exibidas.

frame2 = pd.DataFrame(data, columns=['year','state','pop','debt'])#aqui é pra mostrar que se a coluna debt não existir ele retorna aquele nan = Not a Number
print(frame2)
print(frame2.columns)#pra me mostrar quais são as colunas que existe no frame2
print(frame2['year'])#forma de mostrar a coluna que eu escolher, esse é o metodo mais usado
print(frame2.state)# outra forma de mostrar a coluna que eu escolher
print(frame2.loc[1])#escolho por indice
frame2['debt'] = 16.5#atribuo 16.5 em todos os indices debt
print(frame2)
frame2['debt'] = np.arange(6.)#aqui é numpy e eu acho que aqui ele ia contando até 1 ali em debt
print(frame2)
frame2['eastern'] = frame2['state'] == 'Ohio'#fazer uma atribuição a uma coluna que não existe, eu crio uma nova 
print(frame2)
del frame2['eastern']#exclui a tabela que eu escolher
print(frame2)
















#df = pd.read_excel('obras.xlsx')
#print(df)
#df_sao_paulo = df[df['cidade'] == 'São Paulo']
#df_media = df.groupby('cidade')['custo'].mean()
#pd.options.display.float_format = '{:.2f}'.format

#print(df_media)












#df['total'] = df['preco'] * df['quantidade']
#print(df.nlargest(1,'total')[['material', 'total']])
