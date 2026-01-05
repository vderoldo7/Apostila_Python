import os
import json
os.system("cls")

#A partir desse exemplo começa o ex
# Exemplo mais sofisticado
compras = {
    "cliente": "Ana",
    "itens": [
        {"produto": "Notebook", "valor": 3500},
        {"produto": "Mouse", "valor": 80},
    ]
}

# gravação do dicionário no arquivo 'compras.json'
with open("compras.json", "w") as f:
    json.dump(compras,f, indent=4) # dump no singular -> grava no arquivo

print("Arquivo compras.json gerado com sucesso!!")

# capturar (ler) o arquivo json e jogar no dicionário
with open("compras.json", "r") as f:
    dados = json.load(f) # dados é um dicionario | load no singular carrega um dicionario a partir do arquivo
    print(dados, "Exibiu o dicionario")

print()
for k, v in dados.items(): 
    print(k, "->", v)

#Gravou no dicionário uma nova compra
dados["itens"].append({"produto":"Teclado", "valor":150}) # gravou no dicionario

print(dados, "Exibiu o dicionario")

print()
for k, v in dados.items(): 
    print(k, "->", v)

# gravar a atualizacao do dicionário no arquivo
with open("compras.json", "w") as f:
    json.dump(dados, f, indent=4)

# Exibição dos dados
os.system("clear")
for item in dados["itens"]:
    print(f"- {item['produto']} R$ {item['valor']}")

print()
for n,item in enumerate(dados["itens"]):
    print(f"{n+1} - {item['produto']:12} R$ {item['valor']:8.2f}")

os.system("cls")
#=============================================================================================================

"""
EXERCÍCIO:
Considerando o conteúdo de hoje, faça novas implementações no exemplo COMPRAS.
- Pedir para o usuário digitar o nome dele
- Pedir para o usuário digitar os itens (produto e valor) do pedido
- Gravar no arquivo json (manter as compras anteriores - separe com vírgula)
- Ler o arquivo JSON com as compras
"""
compra = {
    "Cliente":"",
    "itens":[]
}
def entrada(texto:str)->str:
    return input(f"{texto}: ")
def adiciona_dic(d:dict,k:str,v:str)->dict:
    d[k]=v
    return d
def adiciona_lista_em_dic(d:dict,k:str,d2:dict)->dict:
    d[k].append(d2)
    return d
def exibicao(l:list)->None:
    #Joga um primeiro dict no dic
    for dic in l:
        #k:cliente e v:lista de itens
        for k,v in dic.items():
            print(f"{k} -> {v}")
def menu()->None:
    print("Gravar nova compra")
    nome=entrada("Seu nome")

    adiciona_dic(compra,"Cliente",nome)
    produto=entrada("Produto comprado")
    valor=entrada("Valor da compra")

    adiciona_lista_em_dic(compra,"itens",{"Produto":produto,"Valor":valor})
    with open("compras.json","r")as f:
        dado=json.load(f)
    dado=[dado]
    dado.append(compra)
    with open("compras.json","w")as f:
        json.dump(dado,f,indent=4)
    with open("compras.json","r")as f:
        registro=json.load(f)
    exibicao(registro)
    
#================================================
#PROGRAMA PRINCIPAL
menu()