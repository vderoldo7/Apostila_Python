import os
os.system("clear")

notas = {
    "Ana": 8.0,
    "Edson": 10.0,
    "Maria": 2.5,
    "Telma": 6.1,
}

# notas["Ana"] = 9.0 # Modifica o Value
# notas["Marcos"] = 6.0 # Adiciona uma nova key com um value

# Gravação dos dados do dicionário no arquivo
with open("1tdspi.txt", "w", encoding="utf-8") as arquivo:
    for aluno, nota in notas.items():
        arquivo.write(f"{aluno}:{nota}\n")

print("Dicionario gravado no arquivo texto!")

# Lendo o arquivo e jogando os dados no dicionario
notas_recuperadas = {}
with open("1tdspi.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        aluno, nota = linha.strip().split(":")
        notas_recuperadas[aluno] = float(nota)

print("Dicionario com os dados do arquivo texto: ", notas_recuperadas)