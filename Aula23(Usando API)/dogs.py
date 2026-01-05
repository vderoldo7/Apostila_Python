import requests
import os
import webbrowser

# API: https://dog.ceo/api/breeds/list/all

# ============ SUBALGORITMOS
def listar_racas() -> list:
    url = "https://dog.ceo/api/breeds/list/all"
    resposta = requests.get(url) # Captura todos os dados da API
    dados = resposta.json() # Transforma o Json em dicionário
    # "husky":[],"keeshond":[],"kelpie":[],"kombai":[],"komondor":[],
    # ["husky","keeshond","kelpie","kombai","komondor"]
    racas = list(dados["message"].keys())
    return racas

def mostrar_imagem_aleatoria(raca: str) -> str:
    url = f"https://dog.ceo/api/breed/{raca}/images/random"
    resposta = requests.get(url)
    dados = resposta.json()
    #return dados["message"]
    print(f"\nImagem aleatória da raça: {raca.capitalize()}")
    print(dados["message"])
    webbrowser.open(dados["message"])

# ============ PRINCIPAL
while True:
    os.system("clear")
    print("CACHORROS")
    print("0 - SAIR")
    print("1 - Listar raças disponíveis")
    print("2 - Imagens aleatórias de uma raça")

    opcao = input("Escolha: ")
    match opcao:
        case '0':
            break
        case '1':
            nomes_racas = listar_racas()
            for i, r in enumerate(nomes_racas, start = 1):
                print(f"{i}. {r}")
            input("pressione algo para continuar . . . ")
        case '2':
            nomes_racas = listar_racas() # capturei todas as raças existentes na API
            raca = input("Nome da raça: ") # Pedi para o usuário escolher a raça
            if raca in nomes_racas: # Se existir a raça
                mostrar_imagem_aleatoria(raca) # exibe uma url aleatoria da raça
            else:
                print("Raca não encontrada!") # informa que a raça não existe
            input("Digite algo para continuar . . .")
            


 