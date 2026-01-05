import os
os.system("cls")

# ------ SUBALGORITMOS
# Preenche o registro
def preenche_registro(d: dict, campo1: str, campo2: str) -> None:
    d[campo1] = input(f"{campo1}: ")
    d[campo2] = int(input(f"{campo2}: "))

# Adiciona o registro na tabela
def add_reg_tabela(t: list,d:dict) -> None:
    t.append(d.copy())

def exibe_tabela(t: list) -> None:
    print()
    print("REGISTROS\n---------")
    # captura o registro
    for registro in t:
        # captura os items
        for k, v in registro.items():
            print(f"{k} -> {v}")
        print()
# ------- USO - PROGRAMA PRINCIPAL
identificacao = {
    "login":"",
    "senha":0,
}

pessoa = {
    "nome":"",
    "idade":0,
}
tab_identificacao = [] # Tabela é uma lista
tab_pessoa = []

preenche_registro(identificacao, "login", "senha")
add_reg_tabela(tab_identificacao,identificacao)

preenche_registro(identificacao, "login", "senha")
add_reg_tabela(tab_identificacao,identificacao)

preenche_registro(pessoa, "nome", "idade")
add_reg_tabela(tab_pessoa,pessoa)

preenche_registro(pessoa, "nome", "idade")
add_reg_tabela(tab_pessoa,pessoa)

exibe_tabela(tab_identificacao)
print()
exibe_tabela(tab_pessoa)