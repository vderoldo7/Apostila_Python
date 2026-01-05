# ============================ AMBIENTE DE CRIACAO DOS SUBALGORITMOS
# Dividido em PROCEDIMENTO e FUNÇÃO
# PROCEDIMENTO: Executa um procedimento solicitado
'''
Sintaxe de PROCEDIMENTO:
def <nome_procedimento> (<parametros>):
    <corpo do procedimento>
'''
# procedimento sem passagem de parâmetro
def saudacao():
    print("Bom dia Edson!")

# Parâmetro: informações que são passadas do pPROGRAMA PRINCIPAL para o SUBALGORITMO
def saudacao2(usuario):
    print(f"Bom dia {usuario}!")

# Passagem de mais de um parametro
def saudacao3(usuario, hora):
    if hora < 12:
        msg = "Bom dia"
    elif hora < 18:
        msg = "Boa tarde"
    else:
        msg = "Boa noite"
    
    print(f"{msg} {usuario}!")


# FUNÇÃO: Executa um procedimento solicitado e retorna um valor ao programa principal
'''
Sintaxe de FUNÇÃO:
def <nome_procedimento> (<parametros>):
    <corpo do procedimento>
    return <valor_a_ser_retornado>
'''
# Exemplo 1: Criar uma função que retorne o menor entre dois numeros
def menor2n(n1, n2):
    if n1 < n2:
        return n1
    else:
        return n2









# ============================ PROGRAMA PRINCIPAL
import os
os.system("clear")
# Aplicacao do subalgoritmo saudacao()
saudacao()

# Aplicacao do subalgoritmo saudacao2()
'''
saudacao2("Natan")
saudacao2("Beatriz") # o parâmetro é uma constante
nome = input("Nome: ")
saudacao2(nome) # o parâmetro é uma variável
saudacao2(input("Nome: ")) # o parâmetro é uma entrada de dados
'''
# Aplicacao do subalgoritmo saudacao3()
os.system("clear")
saudacao3("Telma", 10)

# Aplicacao da função menor2n()
os.system("clear")
x = menor2n(233, 56)
print(x)
print(f"{menor2n(44,77)}")