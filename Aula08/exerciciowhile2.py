import os
os.system("cls")

inicio=float(input("Valor inicial: "))
fim=float(input("Valor final: "))

if inicio<=fim:
    while inicio<=fim:
        print(inicio, end=(" "))
        inicio=inicio+1
else:
    while fim<=inicio:
        print(fim, end=(" "))
        fim=fim+1