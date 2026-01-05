#Vitor Viana Carneiro Deroldo RM: 565537
#Álvaro Freitas Miranda RM: 565364
#Rafael Pascotte Mercadante RM: 564928
import os
os.system("cls")
#Área das funções:
def exibeComentario(texto:list):
    print("\n===== COMENTÁRIOS =====")
    i = 1
    for comentario in texto:
        print(f"{i}. {comentario}")
        i += 1

 
def adicionaComentario(texto:str)->str:
    comentarios.append(texto)
    return comentarios

def comentarioPositivo(texto)->int:
    contador=0
    for comentario in texto:
        for palavra in positivo:
            if palavra in comentario:
                contador+=1
    return contador
def comentarioNegativo(texto)->int:
    contador=0
    for comentario in texto:
        for palavra in negativo:
            if palavra in comentario:
                contador+=1
    return contador
def comentarioAnalisado(texto:list)->int:
    contador=0
    for comentario in texto:
        for palavra in palavras_comuns:
            if palavra in comentario:
                contador+=1
    return contador

comentarios = [ 
"O produto é excelente e muito bom!", 
"Péssimo atendimento. Horrível!", 
"A entrega foi ruim, mas o produto é bom", 
"Ótimo custo-benefício", 
"Não gostei, é horrível" 
]
palavras_comuns=["da", "de", "do", "das", "dos", "a", "e", "o", "os", "as", "um", "uma", "para", "em", "no", "na"]

negativo=["ruim","péssimo","horrível"]

positivo=["bom","excelente","ótimo","boa"]

#Menu:
while True:
    os.system("cls")
    print("====MENU====\n1.Exibir comentários\n2.Adicionar novo comentário\n3.Analisar comentário\n4.Sair")
    escolha=(input("Escolha uma opção por favor: "))
    
    if escolha=="1":
        os.system("cls")
        exibeComentario(comentarios)
        input("Pressione enter para continuar: ")
    elif escolha=="2":
        os.system("cls")
        adicionaComentario(input("Adicione um novo comentário: "))
        input("Pressione enter para continuar: ")
    elif escolha=="3":
        os.system("cls")
        c_positivo=comentarioPositivo(comentarios)
        c_negativo=comentarioNegativo(comentarios)
        c_uteis=comentarioAnalisado(comentarios)
        print(f"====ANÁLISE DE COMENTÁRIOS====\nComentários positivos: {c_positivo}\nComentários Negativos: {c_negativo}\nPalavras úteis:        {c_uteis}")
        input("Pressione enter para continuar: ")
    elif escolha=="4":
        os.system("cls")
        print("Obrigado por usar esse menu!")
        break
    else:
        os.system("cls")
        print("Escolha umas das opções pedidas por favor!")
        continue    