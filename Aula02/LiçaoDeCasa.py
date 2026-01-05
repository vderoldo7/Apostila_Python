import os
os.system("cls")

qnt_dia=float(input("Digite a quantidade de maços por dia:"))#
valor=float(input("valor do maço:"))                         # Três variáveis
anos=float(input("Quantidade de anos que a pessoa fuma:"))   #
resp=qnt_dia*valor*anos*365
print("Valor total já gasto:",resp)

"""
#calculador de IMC
peso=float(input("Digite seu peso:"))
altura=float(input("Digite sua altura:"))
calculo=peso/(altura*altura)
print("Seu IMC:",calculo)"
"""