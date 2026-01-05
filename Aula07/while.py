import os
os.system("cls")


# Ler o valor inicial - NÃO
inicio = int(input("Valor inicial: ")) # 4
# Ler o valor final - NÃO
fim = int(input("Valor Final: ")) # 7

#Bloco de repetição: (Executa até acabar a condição)
while inicio <= fim:
    # Exibir os números - SIM
    print(inicio, end = " ") # 4 5 6 7
    # Somar 1 para o próximo número - SIM
    inicio = inicio + 1 # 8