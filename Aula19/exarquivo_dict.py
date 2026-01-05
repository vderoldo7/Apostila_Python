import os
os.system("cls")
"""
Enunciado:
A partir do código abaixo, que grava e recupera um dicionário de alunos e notas em um arquivo texto, implemente as seguintes funcionalidades:
1.  Criar um menu interativo para o usuário escolher a operação desejada.
2.  Permitir cadastrar novos alunos e notas, gravando no arquivo e atualizando o dicionário.
3.  Calcular e exibir a média geral das notas de todos os alunos cadastrados.
4.  Exibir o nome e a nota do aluno com a maior nota.
5.  Organizar o código em funções e procedimentos para cada responsabilidade (ex.: gravar no arquivo, ler do arquivo, cadastrar aluno, calcular média, buscar maior nota).
"""
alunos={"Vitor":10,"Thomas":9}
#Subalgorítimos
def menu()->None:
    print("--MENU--\n1-Cadastrar novo aluno\n2-Exibir todas as notas\n3-Calcular média geral\n4-Exibir aluno com maior nota\n5-Sair")
def cadastrar(d:dict)->None:
    with open("alunos.txt","w",encoding="utf-8") as arq:
        for aluno,notas in d.items():
            arq.write(f"{aluno}:{notas}\n")
def novo_aluno()->None:
    with open("alunos.txt","a",encoding="utf-8") as arq:
        nm=input("Nome do aluno: ")
        nt=input("Nota do aluno: ")
        arq.write(f"{nm}:{nt}\n")
def ler(d:dict)->None:
    with open("alunos.txt","r",encoding="utf-8") as arq:
        for linha in arq:
            aluno,nota=linha.strip().split(":")
            d[aluno]=int(nota)
def exibir(d:dict)->None:
    ler(d)
    print("Notas cadastradas:")
    for aluno,nota in d.items():
        print(f"{aluno}\t- {nota}")
def media(d:dict)->None:
    ler(d)
    soma=0
    for nota in d.values():
        soma=soma+nota
    media=soma/len(d)
    print(f"Média das notas: {media}")
def maior_nota(d:dict)->None:
    ler(d)
    maior=None
    aluno=None
    #Pega apenas o primeiro valor da lista
    for maior in d.values:
        break
    for alunos,notas in d.items():
        if notas>maior:
            maior=notas
            aluno=alunos
    print(f"A maior nota é {aluno} tirando {maior}")
#Programa principal

while True:
    menu()
    cadastrar(alunos)
    escolha=int(input("Escolha: "))
    if escolha==1:
        novo_aluno()
        print("Novo aluno cadastrado!")
        input("Aperte enter para continuar...")
    elif escolha==2:
        exibir(alunos)
        input("Aperte enter para continuar...")
    elif escolha==3:
        media(alunos)
        input("Aperte enter para continuar...")
    elif escolha==4:
        maior_nota(alunos)
        input("Aperte enter para continuar...")
    else:
        print("Saindo...")
        break

