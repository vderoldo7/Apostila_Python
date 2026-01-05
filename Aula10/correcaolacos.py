import os
os.system("cls")

#   NO WHILE TRUE O FINAL(BREAK) TEM QUE TER UM IF (BREAK) SEM ELSE
#dado um número, exibir seus 10 primeiros múltiplos
"""
num=int(input("Número: "))
for i in range(1,11,1):
    mult=i*num
    print(mult)
    """


# Exibir os números em formas de tabuada
"""
num=int(input("Número: "))
ultimo=int(input("Até qual número: "))
for i in range(1,ultimo + 1,1):
    mult=i*num
    print(f"{num} x {i} = {mult}")
"""

# Somar números até que seja digitado 0
"""
soma=0
while True:
    num=float(input("Número: "))
    soma=soma+num
    if num==0:
        break

print(soma)
"""

# Dado um número pelo usuário, calcular o fatorial e exibir bonitinho
"""
num=int(input("Número: "))
fat=1
print(f"{num}! =", end="")
for volta in range(num,0,-1):
    fat=fat*volta
    if volta==1:
        print(f" {volta}",end="")
    else:
         print(f" {volta} x", end="")
print(f" = {fat}", end="")
"""

# Verificar se o número dado pelo usuário é primo (Numero primo é um número divisível somente por ele)
opcao="s"
while opcao=="s":
    num=int(input("Número: "))
    qtd=0
    for volta in range (1,num + 1, 1):
        if num % volta==0: #
            qtd = qtd+1 # Quantos divisíveis
    if qtd==2:
        print(f"O número {num} é primo")
    else:
        print(f"O número {num} não é primo")
    opcao=input("Deseja continuar? <s>im ou <n>ão: ")
else:
    print("obrigado por usar o programa")