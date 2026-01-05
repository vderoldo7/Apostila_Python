import os
os.system("cls")

sal = float(input("Salário: "))
if sal<0:
    print("Salário inválido!")
else:
    if sal>=0 and sal<=1518.00:
        inss= (0.075*sal) - 0 
    else:
        if sal>=1518.01 and sal<=2793.88:
            inss=(0.09*sal)-22.77
        else:
            if 2793.89>=sal and sal<=4190.83:
                inss=(0.12*sal)-106.59
            else:
                if sal>=4190.84 and sal<=8157.41:
                    inss=(0.14*sal)-190.40
                else:
                    teto=8157.41*0.14-190.40
                    inss=teto
print(f"INSS: {inss:.0f}")


        
        