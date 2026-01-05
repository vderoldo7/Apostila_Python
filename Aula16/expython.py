#Vitor Viana Carneiro Deroldo RM: 565537
#Jõao Victor Veronesi RM: 565290
#Álvaro Freitas Miranda RM: 565364
import os
os.system("cls")

#Exibe a estrutura
def exibe_estrutura(d: dict) -> None:
    print("\nESTRUTURA:\n---------")
    # Captura os campos e tipos de cada key
    for k, v in d.items():
        print(f"Campo -> {k:8} : Tipo -> {v}")
    print()
#Solicita para o usuário digitar a chave
def solicita_chave()->str:
    return input("\nPonto (.) para finalizar...\nCampo: ")
#Solicitar tipo da chave
def solicita_tipo()->str:
    print(f"1-str\n2-int\n3-float")
    tipo = {"1": str, "2": int, "3": float}
    escolha= input("Escolha: ")
    while escolha not in tipo:
        print("Tipo inexistente!")
        escolha = input("Tipo:\n1 -> str\n2 -> int\n3 -> float\nEscolha: ")
    return tipo[escolha] #Já retorna a escolha fazendo um casting
#Cria o dicionário
def cria_dicionario(d: dict) -> None:
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        # Verifica se há chaves no dicionário para exibir a estrutura
        if len(d) != 0:
            exibe_estrutura(d)

        print("CRIANDO O DICIONARIO\n--------------------")
        # Captura os campos
        campo = solicita_chave()
        # Se ainda quer digitar campos
        if campo != '.':
            # Solicita qual tipo dar ao campo
            tipo=solicita_tipo()
            d[campo]=tipo
        else: 
            print("Dicionário criado!")
            break


#Adiciona os dados em cada chave
def adiciona_dados(d: dict) -> dict:
    os.system("cls" if os.name == "nt" else "clear")
    print("\nPREENCHENDO OS REGISTROS:\n-------------------------")
    # Solicita ao usuário o preenchimento dos campos         
    for k in d.keys(): #passa cada chave do d pro k : str ou int ou float ou bool
        if isinstance(d[k], type): #verifica se o d[k] ainda é um type(str, int...)
            tipo = d[k] #joga o d[k](str, int...) no tipo
        else: #caso o if não ocorra:
            tipo = type(d[k])     #joga no tipo o tipo do d[k]
        if tipo==str:
            d[k]=input(f"str | {k:10} -> ")
        elif tipo==int:
            d[k]=int(input(f"int | {k:10} -> "))
        elif tipo==float:
            d[k]=float(input(f"float | {k:10} -> "))

    return d
#Adiciona cada dicionário em uma lista(tabela)
def preenche_dados(d:dict,t:list)-> None:
    t.append(d.copy())

#Exibe a lista(tabela)
def exibe_tabela(t: list) -> None:
    os.system("cls" if os.name == "nt" else "clear")
    print("\nEXIBINDO A TABELA:\n-------------------")
    # Captura os registros da tabela
    for ind,registro in enumerate(tabela):
        print(f"Registro {ind+1}")
        # Captura os campos e valores de cada registro
        for k, v in registro.items():
            print(f"{k}{(15-len(k))*'.'}: {v}")
        print()

# Uso - PROGRAMA PRINCIPAL

# Cria as estruturas
tabela = []
dicionario = {}

# chama os procedimentos para criar e exibir a estrutura do dicionário
cria_dicionario(dicionario)
exibe_estrutura(dicionario)

# Solicita o preenchimento de dois registros
adiciona_dados(dicionario)
preenche_dados(dicionario, tabela)

adiciona_dados(dicionario)
preenche_dados(dicionario, tabela)

# Exibe o conteúdo da Tabela
exibe_tabela(tabela)