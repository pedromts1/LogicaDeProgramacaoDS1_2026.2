"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

# TODO: Desenvolva o algoritmo abaixo:
# Contadores de erros
contador_error = 0
contador_fail = 0

# Abrindo o arquivo para leitura
with open("log.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        contador_error += linha.count("ERROR")
        contador_fail += linha.count("FAIL")

# Exibindo o relatório
print("===== RELATÓRIO DE ERROS =====")
print("Quantidade de ERROR:", contador_error)
print("Quantidade de FAIL:", contador_fail)
print("Total de falhas:", contador_error + contador_fail)