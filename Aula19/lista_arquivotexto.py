import os
os.system("clear")

# Criar uma lista com nomes
nomes = ["Ana", "João", "José", "Maria"]

# Gravação em arquivo
with open("1tdspi.txt", "w", encoding="utf-8") as arquivo:
    for nome in nomes:
        arquivo.write(nome + "\n")

print("Nomes gravados no arquivo!")

# Ler o arquivo e jogr os nomes na lista
nomes_recuperados = []
with open("1tdspi.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        nomes_recuperados.append(linha.strip())

print("Dados do arquivo passados para a lista",nomes_recuperados)
print(len(nomes_recuperados[0]))