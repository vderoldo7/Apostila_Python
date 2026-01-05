
""""
Dada uma nota pelo usuário, verificar se ela é válida ou não. 
Sabe-se que nota válida é aquela entre 0 ou 10 inclusive. Exibir “XX.X é uma nota
válida.” ou “XX.X é uma nota inválida.”

Testes
Nota: 8.6
8.6 é uma nota válida.

Nota: 12.8
12.8 não é uma nota válida.
"""

'''
OPERADORES LÓGICOS
Python  Java    Teoria  Conceito
not     !       .não.   Negação
and     &&      .e.     Conjunção
or      ||      .ou.    Disjunção
'''
import os
os.system("clear")
nota = float(input("Nota: ")) # -2

# Usando o operador AND
if nota >= 0 and nota <= 10:
#   False     and True
    print(f"{nota} é uma nota válida.")
else:
    print(f"{nota} não é uma nota válida.")

# Usando o operador OR
if nota < 0 or nota > 10:
#   False     and True
    print(f"{nota} não é uma nota válida.")
else:
    print(f"{nota} é uma nota válida.")

# Sem usar operador lógico (usando decisão encadeada)
if nota < 0:
    print(f"{nota} não é uma nota válida.")
else:
    if nota > 10:
        print(f"{nota} não é uma nota válida.")  
    else:
        print(f"{nota} é uma nota válida.")

# Usando o elif
if nota < 0:
    print(f"{nota} não é uma nota válida.")
elif nota > 10:
    print(f"{nota} não é uma nota válida.")  
else:
    print(f"{nota} é uma nota válida.")