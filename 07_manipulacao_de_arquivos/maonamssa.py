arquivo = open("meus_softwares.txt", "a")

for i in range(3):
    nome = input(f"Digite o nome do {i + 1}º software: ")
    arquivo.write(nome + "\n")

arquivo.close()

print("Softwares salvos com sucesso!")