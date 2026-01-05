import os
import pandas as pd
import datetime

os.system("clear")

def nome_arquivo(extensao: str) -> str:
    agora = str(datetime.datetime.now()) # retorna a data/hora do sistema e converte para string
    agora = agora.replace("-","")
    agora = agora.replace(" ","")
    agora = agora.replace(":","")
    agora = agora.replace(".","")
    return agora + extensao


nome_arq = input("Nome da Planilha ou ENTER para gerar um nome automatico!")

if nome_arq == '':
    nome_arq = nome_arquivo(".xlsx")
else:
    nome_arq = nome_arq + ".xlsx"

print(nome_arq)

# gerando os dados
dados = {
    'nome': ['Edson', 'Maria', 'José'],
    'email': ['edson@hotmail.com', 'maria@gmail.com', 'jose@uol.com.br'],
    'cel': ['(11)9484-7373', '(21)94848-3727', '(40)94400-3456'],
}
# Criando um dataframe com os dados
df = pd.DataFrame(dados)

df.to_excel(nome_arq, index = False, header=False, startcol= 4, startrow=5)