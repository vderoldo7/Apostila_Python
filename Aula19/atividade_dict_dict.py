import os
"""
Rafael Pascotte Mercadante RM: 564928
Vitor Viana Carneiro Deroldo RM: 565537
"""
"""
1 - Realizar prova -> Tudo certo
2 - Adicionar questão -> Tudo certo
3 - Listar prova | Média dos alunos -> Tudo certo
"""
# ------------------ SUBALGORITMOS ------------------
def estrutura() -> dict:
    return {
        'Pergunta 1': {
            'pergunta': 'Quanto é 2+2? ',
            'respostas': {'a': '1', 'b': '4', 'c': '5'},
            'resposta_certa': 'b',
        },
        'Pergunta 2': {
            'pergunta': 'Quanto é 3x2? ',
            'respostas': {'a': '4', 'b': '101', 'c': '6', 'd':'34'},
            'resposta_certa': 'c',
        },
        'Pergunta 3': {
            'pergunta': 'Quanto é 1x1? ',
            'respostas': {'a': '4', 'b': '101', 'c': '1'},
            'resposta_certa': 'c',
        },
    }
 
def executar_prova(perguntas: dict) -> int:
    # Executa a prova
    acertos = 0
    print(f"\nRESPONDA AS {len(perguntas)} PERGUNTAS\n")
 
    for pergunta, dados in perguntas.items():
        exibir_enunciado(pergunta, dados)
        resposta = input('Sua resposta: ').strip().lower() # resposta -> b
        if verificar_resposta(resposta, dados['resposta_certa']): # b, c
            acertos += 1
            print("Resposta CORRETA! :]")
        else:
            print("Resposta INCORRETA! :,[" )
        print()
    nota=calcula_nota(acertos,len(perguntas))
    exibir_nota(nota)
    return nota
def add_nova_questao(banco:dict)->None:
    numero = len(banco) + 1
    chave = f"Pergunta {numero}"
 
    pergunta = input("Digite a pergunta: ")
 
    respostas = {}
    while True:
        letra = input("Digite a letra da alternativa (ou ENTER para parar): ").strip().lower()
        if letra == "":
            break
        texto = input(f"Digite o texto da alternativa '{letra}': ")
        respostas[letra] = texto
 
    resposta_certa = input("Digite a letra da resposta correta: ").strip().lower()
 
    banco[chave] = {
        'pergunta': pergunta,
        'respostas': respostas,
        'resposta_certa': resposta_certa
    }
 
    print(f"\n Pergunta adicionada com sucesso: {chave}")
    return banco
   
    
 
def exibir_enunciado(pergunta: str, dados_pergunta: dict) -> None:
    # Exibe a questão e suas alternativas
    print(f'{pergunta}: \n\t{dados_pergunta["pergunta"]}')
    print('Respostas:')
    for alternativa, texto in dados_pergunta['respostas'].items():
        print(f'\t\t{alternativa}) {texto}')
    print()
 
def verificar_resposta(resposta_usuario: str, resposta_certa: str) -> bool:
    # Retorna True se a resposta for correta
    return resposta_usuario == resposta_certa # 'a' == 'c'  

def calcula_nota(acertos: int, total: int)->float:
    nota=(acertos/total)*10
    return nota
def exibir_nota(n:float) -> None:
    # Calcula e mostra a porcentagem de acertos
    print("-"*40)
    print(f'Nota do aluno: {n:.1f}\nDados gravados na tabela com sucesso!')
    print("-"*40)

def alunos(nm:str,nt:int,d:dict) -> None:
    d[nm]=nt

def gravar_alunos_txt(d:dict)->None:
    with open("alunos.txt","a",encoding="utf-8")as arq:
        for aluno,nota in d.items():
            arq.write(f"{aluno} : {nota}\n")

def listar_alunos()->None:
    d={}
    contador=0
    print("Aluno \tNota\n-----------")
    with open("alunos.txt","r",encoding="utf-8")as arq:
        #linha recupera cada linha do arquivo
        for linha in arq:
            aluno,nota=linha.strip().split(":")
            nota=float(nota)
            d[aluno]=nota
            print(f"{aluno}:\t{nota:.1f}")
            contador=contador+nota
            
    exibe_media(media(contador,len(d)))
def media(nota:float,total:int)->float:
    media=nota/total
    return media

def exibe_media(m:float)->None:
    print(f"Média da turma: {m:.1f}")
# ------------------ PROGRAMA PRINCIPAL ------------------
os.system("cls")
prova = estrutura() # prova é a estrutura de dicionarios (prova -> 3 questoes)
tab_aluno={}
while True:
    os.system("cls")
    print("MENU\n----\n0 - sair\n1 - Realizar prova\n2 - Adicionar questão\n3 - Listar prova | Média dos alunos")
    escolha=int(input("Escolha: "))
    if escolha==0:
        print("Saindo...")
        break
    elif escolha==1:
        os.system("cls")
        print("PROVA ELETRÔNICA")
        print("----------------")
        nome=input("Nome do aluno: ")
        nota_aluno=executar_prova(prova)
        alunos(nome,nota_aluno,tab_aluno)
        gravar_alunos_txt(tab_aluno)
        input("Aperte enter para continuar...")
    elif escolha==2:
        os.system("cls")
        add_nova_questao(prova)
        input("Aperte enter para continuar...")
    elif escolha==3:
        os.system("cls")
        listar_alunos()
        input("Aperte enter para continuar...")
    else:

        continue