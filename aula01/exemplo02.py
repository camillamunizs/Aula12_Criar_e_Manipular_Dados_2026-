import pandas as pd

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))    #pip install openpyxl para le arquivos do excell 

print('\nMaior faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].max())
#print(df_vendas['Faturamento total (R$)]) # imprime soemnte a Série Faturamento total

print('\nMaior faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMédia de faturamento: ')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nTotal Geral: ')
print(df_vendas['Faturamento Total (R$)'].sum())


print('Produtos com Faturamento Acima da Média: ')
print(df_vendas['Faturamento total (R$)'].max())
