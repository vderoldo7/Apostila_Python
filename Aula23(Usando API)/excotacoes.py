"""Considere um menu com 5 produtos. Coloque um numero antes de cada produto. Caso o usuário digite o numero, mostre o valor deste produto em dolar e euro.
 
PRODUTOS
1 - DFLKSJFSLA
2 - SALDKFJSL
3 - ALSDKFJ
4 - FDFDFSFS
5 - DFDFAF
Escolha: 2
 
SALDKFJSL - US$ 90 - EU$ 999 - R$ 9999"""
import requests
import os
#Funções==============================
def precos()->list:
    url="https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
    requisicao=requests.get(url)
    dic=requisicao.json()
    cotacao_dolar = dic["USDBRL"]["bid"]
    cotacao_euro = dic["EURBRL"]["bid"]
    cotacao_btc = dic["BTCBRL"]["bid"]
    lista_valores=[float(cotacao_dolar),float(cotacao_euro),float(cotacao_btc)]
    return lista_valores

#Programa principal ==================
produtos_reais={"Mesa de jantar":1000,"Tv":500,"Liquidificador":250,"Ventilador":300,"PS5":3700}
while True:
    os.system("cls")
    print("Preços dos produtos:")
    for n,k in enumerate(produtos_reais.keys(),start=1):
        print(f"{n} -> {k}")
    nome_produto=list(produtos_reais.keys())
    valor_produto=list(produtos_reais.values())
    escolha=int(input("Escolha pelo índice: "))
    valores=precos()
    print(f"{nome_produto[escolha-1]} -> U$={valor_produto[escolha-1]/valores[0]} | E$={valor_produto[escolha-1]/valores[1]} | R$={valor_produto[escolha-1]}")
    input("Digite enter para voltar ao programa principal.......")
