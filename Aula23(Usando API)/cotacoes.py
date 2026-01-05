
import requests #-> Pip install requests
import os
os.system("clear")
def pegar_cotacoes() -> list:
    # Requisição dos dados da API
    requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL")
    # Criei um dicionário a partir do arquivo Json retornado
    requisicao_dic = requisicao.json()
    # Capturei as informações das cotações
    cotacao_dolar = requisicao_dic["USDBRL"]["bid"]
    cotacao_euro = requisicao_dic["EURBRL"]["bid"]
    cotacao_btc = requisicao_dic["BTCBRL"]["bid"]
    # Retornei uma string com as cotações
    moedas = [float(cotacao_dolar), float(cotacao_euro), float(cotacao_btc)]
    return moedas
# PRINCIPAL
m = pegar_cotacoes()
tv = 90
tv_reais = tv * m[0]
print(f"TELEVISÃO\nTV - US$ {tv} - R$ {tv_reais:.2f}")

'''
# versão 1.0 - Retorna uma string com as cotações
# https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL
import requests
import os
os.system("clear")
def pegar_cotacoes() -> str:
    # Requisição dos dados da API
    requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL")
    # Criei um dicionário a partir do arquivo Json retornado
    requisicao_dic = requisicao.json()
    # Capturei as informações das cotações
    cotacao_dolar = requisicao_dic["USDBRL"]["bid"]
    cotacao_euro = requisicao_dic["EURBRL"]["bid"]
    cotacao_btc = requisicao_dic["BTCBRL"]["bid"]
    # Retornei uma string com as cotações
    return f"""
            Dólar.......: R$ {cotacao_dolar}
            Euro........: R$ {cotacao_euro}
            Bitcoin.....: R$ {cotacao_btc}
            """
# PRINCIPAL
print(pegar_cotacoes())
'''
 