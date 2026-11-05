"""
EXERCÍCIO 04: Positivos e Média
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia 6 valores numéricos.
Conte quantos foram estritamente positivos (> 0) e calcule a média aritmética deles.
Imprima a quantidade de positivos e a média formatada com 1 casa decimal.
"""

# TODO: Desenvolva o algoritmo abaixo:

soma_positivos = 0
quantidade_positivos = 0

for _ in range(6):
    valor = float(input("Digite um valor numérico: "))
    if valor > 0:
        soma_positivos += valor
        quantidade_positivos += 1

if quantidade_positivos > 0:
    media = soma_positivos / quantidade_positivos
    print(f"Quantidade de positivos: {quantidade_positivos}")
    print(f"Média aritmética dos positivos: {media:.1f}")
else:
    print("Nenhum valor positivo foi digitado.")