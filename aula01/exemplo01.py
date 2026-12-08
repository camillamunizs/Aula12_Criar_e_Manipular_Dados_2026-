# pip install pandas  = instala bibliotecas desde que o VENV esteja aparecendo 
# source ./venv/Scripts/activate   > ativar terminal 
# clear > limpar terminal 
# pip freeze > congela as bibliotecas e salva no bloco de notas

import pandas as pd

salarios = [
    1650.00, 1850.00, 2100.00, 2300.00, None,
    2800.00, 3200.00, 2500.00, 1750.00, 3500.00,
    4200.00, 3900.00, 2750.00, 3100.00, 4500.00,
    5200.00, 5000.00, 3600.00, 2900.00, 6100.00,
    5500.00, 6800.00, 7200.00, 4100.00, 3300.00,
    8500.00, 7600.00, 5900.00, 9200.00, 5000.00,
    10500.00, 7800.00, 8900.00, 11500.00, 9700.00,
    12500.00, 10800.00, 13500.00, 8200.00, 14500.00,
    16000.00, 5000.00, 17500.00, 13200.00, 19000.00,
    22000.00, 15500.00, 25000.00, 18000.00, 30000.00
]

# print(salarios[5:10]) # lista

# Converte p/ Séries
serie_salarios = pd.Series(salarios)
print(serie_salarios)

# indices especificos
print('\nindices especificos: ')
print(serie_salarios[4])

# Do 4 até o 10 impresso
print('\nDo 4 até o 10 impresso: ')
print(serie_salarios[4:11]) # fatiamento/intervalo


print('\nImprimindo 5,10 e 13: ')
print(serie_salarios[[5,10,13]]) # fatiamento 

# Operações em séries: Acrescentar 220
print('Acrescentar 220 em todos')
serie_salarios = serie_salarios + 220
print(serie_salarios)

print('Calculando o VT R$')
serie_vt = serie_salarios * 0.06
print(serie_vt)


print('\nDepois do desconto do VT')
print(serie_salarios - serie_vt)

print('\nSalários acima de R$ 10000: ')
print(serie_salarios[serie_salarios > 10000])