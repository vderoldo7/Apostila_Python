import os
os.system("cls")

print("Calculadora! Operações apenas de '+' '-' '*' '/(divisão)'") #Printa a mensagem dentro do parenteses
n1=int(input("Número 1")) #Pede o número 1
n2=int(input("Número 2"))  #Pede o número 2
sinal=input("Digite o sinal da operação") #Pede o sinal da operação

if sinal == '+':  #Condição caso o sinal for +
    resultado=n1+n2
    print(resultado)
elif sinal =='-':  #Condição caso o sinal for -
    resultado=n1-n2
    print(resultado)
elif sinal == '*':  #Condição caso o sinal for *
    resultado=n1*n2
    print(resultado)
elif sinal == '/':  #Condição caso o sinal for /
    resultado=n1/n2
    print(resultado)
else:
    print("Digite algum sinal coerente!")