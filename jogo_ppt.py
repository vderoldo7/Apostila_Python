import os
import random 
os.system("cls")

opcoes = ["pedra","papel","tesoura"]
while True:
    pc=random.choice(opcoes)
    print("Jogo do pedra, papel, tesoura (Digite '.' para parar)")
    jogador=input("Escolha as opções (pedra, papel, tesoura): ").lower()
    if pc==jogador:
        os.system("cls")
        print("Empate!")
        input("Pressione qualquer tecla para continuar: ")
        
    elif(jogador=="papel"and pc=="pedra")or(jogador=="pedra"and pc=="tesoura")or(jogador=="tesoura"and pc=="papel"):
        os.system("cls")
        print(f"O jogador ganhou escolhendo {jogador} e o pc {pc}!")
    elif jogador==".":
        os.system("cls")
        print("Saindo...")
        break
    else:
        os.system("cls")
        print(f"O jogador perdeu escolhendo {jogador} e o pc {pc}!")
        input("Pressione qualquer tecla para continuar: ")
    
    