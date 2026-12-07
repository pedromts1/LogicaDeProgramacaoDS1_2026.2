"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:

equipe = {
    101: "Desenvolvedor",
    102: "Analista Ambiental",
    103: "Coordenador"
}

matricula = int(input("Digite sua matrícula: "))

if matricula in equipe:
    print("Cargo:", equipe[matricula])
else:
    print("Matrícula não encontrada!")