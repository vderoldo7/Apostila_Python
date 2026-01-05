
import os
os.system("cls")


genero=input("Digite o gênero: ")
ingresso=0  #Coloca o ingresso nesse valor apenas porque na condição ele vai mudar, se não atender a condição, continua 0
if genero == "m": #Fórmula da condição
     ingresso=50  #Abre bloco da verdade
print(f"""
Valor do ingresso...:R${ingresso:8.2f}  
""") #Printar de uma forma mais organizada
