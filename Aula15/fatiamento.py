import os
os.system("cls")

#          0   1   2   3   4   5   6   7   8   ==> índice positivo
numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90]
#         -9   -8  -7  -6  -5  -4  -3  -2  -1  ==> Índice negativo
import os
os.system("clear")
# fatiamento
print(numeros)

trecho = numeros[0: 5]
print(trecho)
print(numeros[0: 8: 2])
print(numeros[9: 0: -1])
print(numeros[8: 1: -2])
print(numeros[8])
print(numeros[-4])

print(numeros[-1: -8: -2])

# Tupla() - é uma 'lista'com os valores contantes
tupla = (5, 7, "Edson", 45)
print(tupla)
print(tupla[1])