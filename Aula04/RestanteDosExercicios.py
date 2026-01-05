import os
os.system("cls")
"""
#Exercício 6
compra=float(input("Digite o valor da compra em R$: "))
d1=(compra)-(0.10*compra)
d2=(compra)-(0.05*compra)
if compra>1000:
    print(f"Com desconto R$ {d1:.0f} \nValor do desconto: 10%")
else:
    print(f"Com desconto R$ {d2:.0f} \nValor do desconto: 5%")
    """
#Exercício 7
salario=float(input("Digite o salário fixo: "))
venda=float(input("Digite o Valor da Venda: "))
if venda>100000:
    print(f"Bônus R$ {2*salario}")
else:
    print(f"Bônus R$ {1.5*salario}")
