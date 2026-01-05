import os
os.system("cls")
"""
 #1.Pedir dois números ao usuário e exibir em ordem decrescente.

n1=int(input("Número 1: "))
n2=int(input("Número 2: "))

if n1<=n2:
    while n1<=n2:
        print(n2)
        n2=n2-1
else:
    while n2<=n1:
        print(n1)
        n1=n1-1
"""
"""
#2.Dado um número, exibir os seus 10 primeiros múltiplos.
n1=int(input("Número: "))
n2=n1*10
aux=n1
while n1<=n2:
    print(n1)
    n1=n1+aux
"""

 #3.Dados 5 números pelo usuário, exibir o de maior valor
n1=int(input("N1: "))
n2=int(input("N2: "))

if n1>n2:
    while n1>n2:
        print(f"Maior valor {n1}")
        n2=n1+n2
else:
    while n2>n1:
        print(f"Miaor valor {n2}")
        n1=n1+n2