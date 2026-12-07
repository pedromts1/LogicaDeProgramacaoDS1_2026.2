"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:
# Criando dois conjuntos de estudantes
alunos_web = {"João", "Maria", "Pedro", "Ana"}
alunos_banco = {"Maria", "Pedro", "Carlos", "Lucas"}

# Calculando a interseção
intersecao = alunos_web & alunos_banco

# Calculando a diferença
diferenca = alunos_web - alunos_banco

# Exibindo os resultados
print("Alunos nas duas disciplinas:", intersecao)
print("Alunos apenas em Web:", diferenca)