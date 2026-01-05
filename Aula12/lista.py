# Listas - Estrutura de dados dinâmica

# ----- MÉTODOS PARA LISTAS
# Criando uma lista vazia
import os
os.system("cls")
lista = list() # ou lista = []
print(lista)

# inicializando uma lista com valores
import os
os.system("cls")
#          0    1     2       3     4
lista = ["CP2", 0, "susto", False, 3.4]
print(lista) # exibe a lista inteira
print(lista[0]) # exibe um elemento específico

# append(elemento) - insere um elmento no final da lista
import os
os.system("cls")
#          0    1     2       3     4
lista = ["CP2", 0, "susto", False, 3.4]
print(lista) # exibe a lista inteira
lista.append("Novo") # inserindo por constante
print(lista)
x = "feriado"
lista.append(x) # inserindo por variáveis
print(lista)
lista.append(input("Elemento: ")) # inserido pelo usuário
print(lista)

# insert(indice, elemento) - insere um elemento em alguma posicao da lista
import os
os.system("cls")
#          0    1     2       3     4
lista = ["CP2", 0, "susto", False, 3.4]
print(lista) 
lista.insert(2, "Edson")
print(lista)

# pop([indice]) - remove um elemento da lista
import os
os.system("cls")
#          0    1     2       3     4      => índice
lista = ["CP2", 0, "susto", False, 3.4] #  => elemento
print(lista) 
lista.pop() # remove o ultimo elemento
print(lista)
lista.pop(0) # remove o ultimo elemento
print(lista)

# remove(elemento) - remove o elemento especificado da lista
import os
os.system("cls")
#          0    1     2       3     4
lista = ["CP2", 0, "susto", False, 3.4]
print(lista) 
lista.remove("susto") 
print(lista)


# index(elemento) - retorna o indice do elemento
import os
os.system("cls")
#         0    1     2
lista = [22, 57.7, "Lógica"]
indice = lista.index(22)
print(f"Índice = {indice}")


# count(elemento) - conta quantos elementos específicos há na lista
import os
os.system("cls")
lista = [22, 22, 57.7, "Lógica"]
qtd = lista.count(99)
print(f"Quantidade = {qtd}")

# len(objeto) - conta quantos elementos há no objeto
import os
os.system("cls")
#        0   1    2       3
lista = [22, 22, 57.7, "Lógica", 5, 9, 8]
for indice in range(0, len(lista), 1):
    print(f"{indice} -> {lista[indice]}")

qtd_elementos = len(lista) # contar quantos elementos há na lista
print(f"Quantidade = {qtd_elementos}")

# sum(vetor) - soma os elementos do vetor
import os
os.system("cls")
lista = [19, 4, 25, 33, -5]
print(sum(lista))

# + -> concatenar listas
import os
os.system("cls")
lista1 = [1,2,3]
lista2 = [4,5,6]
lista3 = lista1 + lista2
print(lista1, lista2, lista3)

# extend(lista) - insere uma lista no final da outra
import os
os.system("cls")
lista1 = [1,2,3]
lista2 = [4,5,6]
print(lista1, lista2)
lista1.extend(lista2) # insina no final da lista 1 a lista 2
print(lista1, lista2)

# copy() - efetua a cópia de uma lista
import os
os.system("cls")
lista1 = [1,2,3,4,5,6]
lista2 = lista1.copy()
lista1.append(7)
print(lista1)
print(lista2)


'''
lista1 = [1,2,3,4,5,6]
lista2 = lista1
print(lista1)
print(lista2)
lista1.append(7)
print(lista1)
print(lista2)
lista2.append(8)
print(lista1)
print(lista2)
'''


# sort([reverse]) - ordena uma lista
import os
os.system("cls")
lista_original = [43, 7, 12, 99, 52]
print(lista_original)
lista_ordenada_crescente = lista_original.copy() 
lista_ordenada_crescente.sort()
print(f"Ordem crescente: {lista_ordenada_crescente}")
lista_ordenada_decrescente = lista_original.copy()
lista_ordenada_decrescente.sort(reverse = True)
print(f"Ordem decrescente: {lista_ordenada_decrescente}")
print(lista_original, lista_ordenada_crescente, lista_ordenada_decrescente)


# reverse() - inverte a ordem dos elementos
import os
os.system("cls")
lista = [43, 7, 12, 99, 52]
print(lista)
lista.reverse()
print(lista)

# clear() - apaga os elementos da lista
import os
os.system("cls")
lista = [43, 7, 12, 99, 52]
print(lista)
lista.clear()
print(lista)

# del (objeto) - remove o objeto da memoria
import os
os.system("cls")
lista = [43, 7, 12, 99, 52]
print(lista)
del (lista)
print(lista)