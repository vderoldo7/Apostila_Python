import os
os.system("clear")


continua = "s" # s de sim

while continua == 's':
    print("\nEstou aprendendo esta doideira")
    continua = input("Exibir a frase novamente? <s>im ou <n>ão?") # y
    if continua != 's' and continua != 'n':
        continua = input(f"Você digitou '{continua}'. Digite <s>im ou <n>ão.")
        continua = 's'
        continue
    
    print("Será que vai executar?")
else:
    print("\nObrigado por usar o nosso sistema super avançado!")

'''
while continua == 's':
    print("\nEstou aprendendo esta doideira")
    continua = input("Exibir a frase novamente? <s>im ou <n>ão?") # y
    if continua != 's' and continua != 'n':
        # True and True
        print("Amigão, voce não digitou s ou n. ABORTEI!")
        break #interrompeu a execução do laço

else:
    print("\nObrigado por usar o nosso sistema super avançado!")
'''















'''
# aplicando o continue
while continua == "s":
    print("Linha 1")
    print("Linha 2")
    print("Linha 3")
    continue
    print("Linha 4")
    print("Linha 5")
    print("Linha 6")
else:
    print("O programa foi executado sem interrupção")
'''
'''
# aplicando o else
while continua == "s":
    print("Linha 1")
    print("Linha 2")
    print("Linha 3")
    print("Linha 4")
    print("Linha 5")
    print("Linha 6")
    continua = "n"
else:
    print("O programa foi executado sem interrupção")
'''

'''
# aplicando o break
while continua == "s":
    print("Linha 1")
    print("Linha 2")
    print("Linha 3")
    break
    print("Linha 4")
    print("Linha 5")
    print("Linha 6")
    continua = "n"
'''