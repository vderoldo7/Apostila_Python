import os
os.system("cls")
"""
nota1=float(input("Nota 1: "))
if nota1 >=0 and nota1 <=10:
    nota2=float(input("Nota 2: "))
    if nota2 >=0 and nota2<=10:
        media=(nota1+nota2)/2
        if media>=6:
            print(f"Média {media} válida!")
        else:
            print(f"Média {media} inválida!")
    else:
        print(f"Nota {nota2} inválida!")
else:
    print(f"Nota {nota1} inválida!")      
"""

nota1=float(input("Nota1:"))
if nota1<0 or nota1>10:
    print("Nota inválida!")
else:
    if nota1>=0 and nota1<=10:
        nota2=float(input("Nota2:"))
        if nota2<0 or nota2>10:
            print("Nota inválida!")
        else:
            media=(nota1+nota2)/2
if media>=6:
    print(f"Sua média {media:.0f} é válida!")
else:
    print(f"Sua média {media:.0f}")

        
    

