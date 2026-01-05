import os
os.system("cls")

def nota_valida(nota:float) -> bool:
    return nota>=0 and nota<=10

if nota_valida(6):
    print("Nota Válida!")
else:
    print("Nota Inválida!")

def menor_valor(n1:int,n2:int,n3:int) -> int:
    menor=n1
    if menor>n2 and n3>n2:
        menor=n2
    elif menor>n3 and n2>n3:
        menor=n3
    else:
        menor=n1
    return menor

