#--------------------------Área do subalgorítimo
def proximo(n1):
    return n1 + 1

def idade(ano_nascimento:int) -> int: #igual no java
    return 2025 - ano_nascimento

def idade2(dias:int) -> int:
    qtd=2025*365
    return qtd - dias

def dias_vida(idade:int) -> int:
    return idade*365



#--------------------------Área do programa
import os
os.system("cls")
"""
x=proximo(2)
print(x)
print(proximo(45))
"""

# EXERCÍCIOS:
# 1. Criar uma função chamada 'idade' que passará por parâmetro o ano de nascimento e
# retornará a idade.
print(idade(2007))
 
# 2. Criar uma função chamada 'idade2' que passará por parâmetro os dias de vida de uma pessoa e
# retornará a idade.
 
 
# 3. Criar uma função chamada 'dias_vida" que passará a idade por parâmetro e retornará
# quantos dias de vida a pessoa tem
print(dias_vida(18))

# 4.Calculo das raizes da equacao do segundo grau: ax2 + bx + c = 0
# Primeiramente, fazer um programa que calcule as raizes da equacao do segundo grau.
# Segundamente, aplicar funções e procedimentos on for possível
# REQUISITOS:
# - Calcular o valor de delta
# - calcular o valor de x1
# - calcular o valor de x2
# - verifica se é negativo um valor
# - o valor de a nao pode ser 0
def equ_2grau(a:float, b:float, c: float) -> float:
    delta=(b**2)-4*a*c
    x1=(-b + (delta**0.5)) / (2*a)
    x2=(-b - (delta**0.5)) / (2*a)
    if delta==0:
        return x1
    elif delta!=0:
        return x1 , x2
    if a==0:
        return False
    else:
        return True
    


if equ_2grau(9,-12,4):
    print("É uma equação do segundo grau")
    print(f"{equ_2grau(9,-12,4):.2f}")
else:
    print("Não é uma equação do segundo grau")
    
"""
if a==0:
    print ("é uma eq de 2 grau")
else:
    print("não é uma equ de 2 grau")
   """ 


"""
# Verificar se uma nota é válida ou não: bool

def nota_valida(nota: float) -> bool:
    if nota >=0 and nota <= 10:
        return True
    else:
        return False

# Principal

if nota_valida(3.5):
    print("Nota valida")
else:
    print("Nota invalida")
"""