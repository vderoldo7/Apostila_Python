import os
os.system("cls")
# Exercício:
# 1. Fazer um programa que peça ao usuário a digitação de linhas. 
# Estas linhas serão lidas e gravadas até que seja digitado vazio (enter)
# Depois de digitadas as linhas exibí-las e perguntar se deseja duplica-las no arquivo.
# Se a resposta for sim, duplicá-las e exibi-las, caso contrário, permanecerão as mesmas linhas.

with open("arquivo.txt","a+",encoding="utf-8") as arq:
    documento=[]
    print("output: ")
    while True:
        linha=input("Linha: ")
        if linha !="":
            documento.append(linha+"\n")
        else:
            break
    arq.writelines(documento)
    arq.seek(0)
    print("Exibindo linhas: ")
    print(arq.read())
escolha=input("Deseja duplicar as linhas? (s/n): ")
if escolha=="s":
    with open("arquivo.txt", "r", encoding="utf-8") as arq:
        copia = arq.read()

    with open("arquivo.txt", "a", encoding="utf-8") as arq:
        arq.write(copia)

    with open("arquivo.txt", "r", encoding="utf-8") as arq:
        print("\nLinhas duplicadas:")
        print(arq.read())
else:
    with open("arquivo.txt", "r", encoding="utf-8") as arq:
        print("\nSem duplicação, conteúdo atual:")
        print(arq.read())