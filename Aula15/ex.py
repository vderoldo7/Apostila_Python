import os
os.system("cls")

# 1 - fazer uma função que conte quantos a (maiúsculo ou minúsculo ) tem na frase
def cont_a(f:str) -> int:
    qtd=0
    for i in range(0, len(f),1):  #len vai contar quantos indices tem na string
        if f[i]=="a" or f[i]=="A":
            qtd=qtd+1
    return qtd
# 2 - Dada uma frase, contar quantas vogais existem nela
def conta_vogais(f:str) -> int:
    vogais="aeiouAEIOU"
    qtd=0
    for l in f:    # está jogando cada letra de f em l (uma por repetição do laço)
        if l in vogais:       # se a letra que foi jogada em l está no laço
            qtd +=1
    return qtd

# 3 - Dada uma frase por parâmetro, retornar quantas palavras tem nela
def cont_palavras(f:str) -> int:
    palavras="qwertyuiopasdfghjklçzxcvbnmQWERTYUIOPASDFGHJKLÇZXCVBNM"
    qtd=0
    for l in f:
        if l in palavras:
            qtd +=1
    return qtd
# 4 - Dada uma frase por parâmetro, retornar a frase invertida
def frase_invertida(f:str) -> int:
    return f[::-1]




#========================== Área do programa



frase="Amanhã é quarta-feiraa!?"
print(cont_a(frase))
print(conta_vogais(frase))
print(cont_palavras(frase))
print(frase_invertida(frase))
        
    