"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

# TODO: Desenvolva o algoritmo abaixo:
# Criando e escrevendo no arquivo
with open("acessos_laboratorio.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Turma 1 - Entrada: 07:00 | Saída: 08:00\n")
    arquivo.write("Turma 2 - Entrada: 08:00 | Saída: 09:00\n")
    arquivo.write("Turma 3 - Entrada: 09:00 | Saída: 10:00\n")

print("Horários salvos com sucesso!")