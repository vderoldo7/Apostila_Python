"""
Exercício (UTILIZE SOMENTE CONCEITOS APRESENTADOS EM AULA)

1. Faça uma função que passe por parâmetro uma lista preenchida com os valores inteiros (abaixo) e retorne uma lista
com elementos únicos (distintos) em ordem crescente (sem usar o sorted) RESOLUÇÃO NO FINAL DO ARQUIVO.

lista = [3, 6, 5, 9, 6, 4, 2, 4, 5, 3]
lista_new = valores_unicos (lista)
lista_new = [2, 3, 4, 5, 6, 9] 
"""

import os
os.system("clear")

# set() -> conjuntos
'''
CARACTERÍSTICAS:
- ARMAZENAM SOMENTE ITENS NAO DUPLICADOS
- SUPORTA OPERACOES MATEMARICAS DE CONJUNTOS
- NAO É POSSIVEL INTERAGIR COM UM ELEMENTO UNICO DO CONJUNTO
- SUPORTA QUALQUER TIPO INT, FLOAT, STRING
- SÃO ESCRITOS ENTRE CHAVES
'''

# inicializando um set (conjunto) vazia
os.system("clear")
lista = [3,7, 7, 7, 7, 6, 1, 3, 6]
print(lista)
conjunto = set(lista)
print(conjunto)
lista = list(conjunto)
print(lista)

# Adicionando um item em um set (add)
conjunto = {4,6,2,8,9,9}
os.system("clear")
print(conjunto)
conjunto.add(23)
conjunto.add(23)
print(conjunto)

# Removendo um elemento do conjunto
os.system("clear")
conjunto = {4,6,2,8,9}
print(conjunto)
conjunto.remove(6)
# conjunto.remove(10)
print(conjunto)

# discard - remove um item, caso nao exista, segue a vida
os.system("clear")
conjunto = {4,6,2,8,9}
print(conjunto)
conjunto.discard(6)
conjunto.discard(10)
print(conjunto)

# clear - apaga todos os elementos
os.system("clear")
conjunto = {4,6,2,8,9}
print(conjunto)
conjunto.clear()
print(conjunto)

# ========= OPERAÇÕES MATEMATICAS COM CONJUNTOS
# union - une dois conjuntos
os.system("clear")
a = {0,2,4,6,8}
b = {0,1,3,5,7, 8}
c = a.union(b)
print(a)
print(b)
print(c)

# | - une dois conjuntos
os.system("clear")
a = {0,2,4,6,8}
b = {0,1,3,5,7,8}
c = a | b
print(a)
print(b)
print(c)

# intersection - intersecção dois conjuntos
os.system("clear")
a = {0,2,4,6,8}
b = {0,1,3,5,7,8}
c = a.intersection(b)
print(a)
print(b)
print(c)

# & - intersecção dois conjuntos
os.system("clear")
a = {0,2,4,6,8}
b = {0,1,3,5,7,8}
c = a & (b)
print(a)
print(b)
print(c)

# operador de associação: in
os.system("clear")
planetas = {"terra", "marte", "jupiter", "venus"}
print("terra" in planetas)


# 
planetas1 = {"terra", "marte", "jupiter", "venus"}
planetas2 = {"terra", "marte", "jupiter", "venus"}
os.system("clear")
print(planetas1 == planetas2)
print(planetas1 != planetas2)











"""
"""
"""
# Resolução com lógica de programação

def valores_unicos(l: list[int]) -> list[int]:
    unica = []
    for item in l:
        if item not in unica:
            unica.append(item)

    return ordena_lista(unica)

def ordena_lista(l:list) -> list:
    for i in range(len(l)-1): # i -> travar a posicao | 1 - 4
        for j in range(i+1,len(l)): # j -> os próximos | 2 - 5
            if l[i] > l[j]:
                l[i], l[j] = l[j], l[i]
    return l

lista = [3, 6, 5, 9, 6, 4, 2, 4, 5, 3]
lista_new = valores_unicos (lista)
print(lista_new)
"""
"""
import os
os.system("clear")
# Resolução com recurso do Python

def valores_unicos_set(l: list[int]) -> list[int]:
    return list(set(l))

lista = [3, 6, 5, 9, 6, 4, 2, 4, 5, 3]
lista_new = valores_unicos_set (lista)
print(lista_new)
"""