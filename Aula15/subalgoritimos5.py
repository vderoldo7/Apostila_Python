# DEFINIÇÃO DO SUBALGORITMO ITERATIVO
def contagemIterativa(inicio: float, limite: float) -> None:
    while inicio <= limite:
        print(inicio, end = " ")
        inicio += 1
    else:
        print("Fim!")

# DEFINIÇÃO DO SUBALGORITMO RECURSIVO
#                       5               4
def contagemRecursiva(inicio: float, limite: float) -> None:
    if inicio > limite:
        print("Fim!")
    else:
        print(inicio, end = " ")
        #                   5       ,    4
        contagemRecursiva(inicio + 1, limite)


import os
os.system("cls")
contagemIterativa(2, 4)
contagemRecursiva(2, 4)