import os
os.system("cls")

v1=int(input("Valor 1: "))
sinal=input("Sinal desejado: ")
v2=int(input("Valor 2: "))
"""
if sinal=="+":
    resultado=v1+v2
else:
    if sinal=="-":
        resultado=v1-v2
    else:
        if sinal=="*" or sinal=="/":
         print("Sinal inválido")

print(f"Resultado: {resultado:.0f}")
"""
possivel=True
match sinal:
    case "+":
        resultado=v1+v2
        print(f"Resultado: {resultado:.0f}")
    case "-":
        resultado=(v1)-(v2)
        print(f"Resultado: {resultado:.0f}")
    case "*"|"."|"x"|"X":
        resultado=v1*v2     
    case "/":
        if v2 !=0:
            resultado=v1/v2
        else:
            if v2==0:
                print("Não há número divisível por 0")  
                possivel=False 
    case _:
        print("Sinal inválido!")
        possivel=False
if possivel:
    print(f"Resultado: {resultado:.0f}")

         