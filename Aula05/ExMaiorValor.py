import os
os.system("cls")

v1=float(input("Valor 1: "))
v2=float(input("Valor 2: "))
v3=float(input("Valor 3: "))
if v1> v2 and v1 > v3:
    print(f"Valor {v1:.0f} é o maior")
else:
    if v2> v3 and v2>v1:
        print(f"Valor {v2:.0f} é o maior")
    else:
        if v3>v1 and v3>v2:
            print(f"Valor {v3:.0f} é o maior")
