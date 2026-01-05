import os
os.system("cls")
#Campo das funções/procedimento
def cria_dicionario(d:dict)->dict:
    while True:
        os.system("cls")
        exibe_estrutura(dicionario)
        print()
        print("CRIANDO DICIONÁRIO\n==================")
        print()
        print("Ponto (.) para finalizar")
        campo=input("Campo: ")
        if campo==".":
            break
        print("1-str\n2-int()\n3-float()\n4-bool()")
        escolha=input("Tipo: ")
        if escolha=="1":
            str(campo)
            d[campo]=str
        elif escolha=="2":
            d[campo]=int
        elif escolha=="3":
            d[campo]=float
        elif escolha=="4":
            d[campo]=bool
        else:
            print("Escolha uma opção coerente!")
            continue
    return d
def exibe_estrutura(d:dict)->None:
    os.system("cls")
    print("ESTRUTURA\n=========")
    for k, tipo in d.items():
        print(f"Campo -> {k} : Tipo -> {tipo}")
def preenche_registro(t:list,d:dict)->list:
    os.system("cls")
    
    print("PREENCHENDO OS REGISTROS\n========================")
    for k in d.keys(): #passa cada chave do d pro k : str ou int ou float ou bool
        if isinstance(d[k], type): #verifica se o d[k] ainda é um type(str, int...)
            tipo = d[k] #joga o d[k](str, int...) no tipo
        else: #caso o if não ocorra:
            tipo = type(d[k])     #joga no tipo o tipo do d[k]
        if tipo==str:
            d[k]=input(f"str | {k} -> ")
        elif tipo==int:
            d[k]=int(input(f"int | {k} -> "))
        elif tipo==float:
            d[k]=float(input(f"float | {k} -> "))
        elif tipo==bool:
            d[k]=bool(input(f"bool | {k} -> "))
        else:
            d[k]=type((tipo)(input(f"{type(tipo)} | {k} -> ")))
    return t.append(d.copy())
def exibe_tabela(t:list)->None:
    os.system("cls")
    print("EXIBINDO A TABELA\n=================")
    print("Registro 1:")
    for k,v in t[0].items():
        print(f"{k} -> {v}")
    print()
    print("Registro 2:")
    for k,v in t[1].items():
        print(f"{k} -> {v}")


# Uso - PROGRAMA PRINCIPAL

# Cria as estruturas
tabela = []
dicionario = {}

# chama os procedimentos para criar e exibir a estrutura do dicionário
cria_dicionario(dicionario)
exibe_estrutura(dicionario)

# Solicita o preenchimento de dois registros
preenche_registro(tabela, dicionario)
preenche_registro(tabela, dicionario)

# Exibe o conteúdo da Tabela
exibe_tabela(tabela)