import os
os.system("cls")

#Ex.3 contar quantos são ímpares
v = [65, 88, -23, 99, 12, -4, 22, 40, 34, -10]
media=32.3

v2=[0,0,0,0,0,0,0,0,0,0]
aux=-1
i=0
while True:
    v2[i]=v[aux]
    aux=aux-1
    i=i+1
    if i>9:
        break
print(f"V1 = {v}\nV2={v2}")

