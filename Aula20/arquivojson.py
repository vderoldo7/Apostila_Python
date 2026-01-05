# biblioteca nativa -> o python reconhece
# biblioteca externa -> o python não reconhece, deve ser instalada.

# Principais métodos JSON
"""
- json.load()   -> Lê JSON de um arquivo
- json.loads()  -> Converte string JSON em dicionário Python
- json.dump()   -> Escreve dicionário em arquivo JSON -> dicionario -> ARQUIVO json
- json.dumps()  -> Converte dicionário Python em string JSON -> dicionário -> STRING json
"""

# Modelo de formato json
"""
{
    "nome":"Edson de Oliveira",
    "idade": 51,
    "cidade": "São paulo",
}
"""
import json
import os
os.system("clear")

# ler Formato string para dicionário
'''
dados = '{"nome":"Carlos", "idade":30}'
obj = json.loads(dados) # string JSON -> DICIONARIO
print(obj, type(obj))
print(obj["nome"])
print(obj["idade"])
'''

# Converter dicionário em string JSON
'''
pessoa = {"nome":"Maria", "idade": 22}
json_str = json.dumps(pessoa) # (dicionario)
print(json_str, type(json_str))
'''

# Salvar um dicionário em um arquivo JSON
'''
dados = {"produto":"Notebook", "preco": 3500} # dicionario

with open("dados.json","w", encoding="utf-8") as f: # arquivo
    json.dump(dados, f, indent=4)

print(dados)
'''

# Ler Json de um arquivo para um dicionario
'''
with open("dados.json","r", encoding="utf-8") as f: 
    dados = json.load(f) # dados é um dicionario

print(dados)

for k, v in dados.items():
    print(k, v)

print(dados["produto"])
'''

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

"""
EXERCÍCIO:
Considerando o conteúdo de hoje, faça novas implementações no exemplo COMPRAS.
- Pedir para o usuário digitar o nome dele
- Pedir para o usuário digitar os itens (produto e valor) do pedido
- Gravar no arquivo json (manter as compras anteriores - separe com vírgula)
- Ler o arquivo JSON com as compras
"""