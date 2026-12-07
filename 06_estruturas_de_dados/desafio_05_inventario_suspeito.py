"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:

# Lista de itens do laboratório (com duplicatas)
itens = ["Microscópio", "Béquer", "Proveta", "Béquer", "Microscópio", "Luva"]

# Eliminar duplicatas usando set
itens_unicos = set(itens)

print("Itens únicos:", itens_unicos)

# Dicionário do inventário
inventario = {
    "Microscópio": 5,
    "Béquer": 10,
    "Proveta": 7,
    "Luva": 20
}

# Consultar um item pelo terminal
item = input("Digite o nome do item que deseja consultar: ")

# Usar .get() para evitar erro KeyError
quantidade = inventario.get(item, "Item não encontrado no inventário!")

print("Quantidade:", quantidade)