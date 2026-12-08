
import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

# Exibe a série completa com as quantidades de em estoque
serie_estoque = pd.Series(estoque)
print(serie_estoque)


# Consulte a quantidade disponível no 8º produto
print('\nQuantidade disponível: ')
print(serie_estoque[8])


# Exibe as quantidades dos produtos que ocupam o indice 20 até 30
print('\nQuantidade disponível: ')
print(serie_estoque[20:31])


# Consulte as quantidades dos produtos nas posições 3, 7 e 15
print('\nQuantidade disponível: ')
print(serie_estoque[[3,7,15]])


# Acrescente 10 unidades ao estoque de todos os produtos
print('\nAcrescentar 10 unidades em todos: ')
serie_estoque = serie_estoque + 10
print(serie_estoque)

# Calcule a saída de 5 unidades em todos os produtos
print('\nSaída de 5 unidades em todos: ')
serie_estoque = serie_estoque - 5
print(serie_estoque)

# Produtos com estoque superior a 50 unidades
print('\nEstoque acima de 50 unidades: ')
print(serie_estoque[serie_estoque > 50])

# Produtos que possuem 30 unidades
print('\nEstoque com 30 unidades: ')
print(serie_estoque[serie_estoque == 30])

