"""
EXERCÍCIO 03: Adição ao Final de Arquivo (Append)
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Abra o arquivo `despesas_viagem.txt` no modo 'a' e anexe uma nova linha
de despesa sem apagar o histórico anterior.
"""

# TODO: Desenvolva o algoritmo abaixo:
# Abrindo o arquivo no modo append (a)
with open("despesas_viagem.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Alimentação: R$ 50,00\n")

print("Nova despesa adicionada com sucesso!")