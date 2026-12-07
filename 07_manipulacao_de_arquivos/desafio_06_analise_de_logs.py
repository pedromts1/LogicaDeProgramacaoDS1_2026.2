"""
DESAFIO 06: AUDITORIA E ANÁLISE DE LOGS SUSPEITOS
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Abra um arquivo de log, percorra suas linhas e contabilize quantas vezes
as palavras "ERROR" ou "FAIL" aparecem.
"""

# TODO: Desenvolva o script de auditoria abaixo:
# Abrindo o arquivo de log
erros = 0

with open("log.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        if "ERROR" in linha or "FAIL" in linha:
            erros += 1

# Exibindo o resultado
print("Quantidade de linhas com ERROR ou FAIL:", erros)