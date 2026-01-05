import os
import csv
import pandas as p
from datetime import datetime

os.system("cls")
strprof="Hoje, quinta, aprendi a criar planilhas com o pandas! Depois vieram as datas. Por fim, fizemos calculo com datas"
data=datetime.now()
nome=input("Digite seu nome: ")
arquivo_nome=nome+data.strftime("%d%m%Y%H%M")
#limpo = strprof.replace(" ", "").replace(",", "").replace("!", "").replace(".", "")
limpo=[]
for i in strprof:
    if "," in strprof or "." in strprof or " " in strprof or "!" in strprof:
        limpo.append(i)
with open(arquivo_nome+".csv",mode="w", newline="", encoding="utf-8")as arq:
    escritor=csv.writer(arq,delimiter=";")
    escritor.writerow(limpo)