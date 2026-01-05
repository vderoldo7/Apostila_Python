import os 
os.system("cls") 

v = [65, 88, -23, 99, 12, -4, 22, 40, 34, -10]
media=32.3
escolha = 1 
while escolha != 0:  
    print("0 - SAIR") 
    print("1 - Ex. 1 Exibir dados negativos")
    print("2 - Ex. 2 Dados menores que a média e negativos") 
    print("3 - Ex. 3 Número de elementos ímpares") 
    print("4 - Ex. 4 Segundo vetor com os elementos do primeiro vetor invertidos") 
     
    # Pede para o usuário digitar o número do exercício 
    escolha = int(input("Escolha: ")) 
     
    # Executa o exercício escolhido pelo usuário 
    match escolha: 
        case 0: 
            print("Atividade finalizada!") 
        case 1: 
            print(""" 
            1 - FOR 
            2 -  WHILE 
            3 - WHILE TRUE 
            """) 
            opcao =  int(input("Escolha: ")) 
            if opcao == 1:
                for i in range(0,10,1):
                    if v[i]<0:
                        print(v[i])
          
            elif opcao == 2:
                i=0
                while i<10:
                    if v[i]<0:
                        print(v[i])
                    i=i+1
                
            elif opcao == 3:
                i=0
                while True:
                    if i>9:
                        break
                    if v[i]<0:
                        print(v[i])
                    i=i+1
                 
            else: 
                print("Opção inválida") 
 
        case 2: 
            print(""" 
            1 - FOR 
            2 -  WHILE 
            3 - WHILE TRUE 
            """) 
            opcao =  int(input("Escolha: ")) 
            if opcao == 1:
                cont=0
                for i in range(0,10,1):
                    if v[i]<media:
                        cont=cont+1
                        print(v[i], end=" ")
                print(f" . {cont} menores que a média")
                 
            elif opcao == 2:
                i=0
                cont=0
                while i<10:
                    if v[i]<media:
                        cont=cont+1 
                        print(v[i],end=" ")
                    i=i+1
                print(f" . {cont} menores que a média") 
                
            elif opcao == 3:
                i=0
                cont=0
                while True:
                    if i>9:
                        break
                    if v[i]<media:
                        cont=cont+1
                        print(v[i])
                    i=i+1
                print(f" . {cont} menores que a média")
 
            else: 
                print("Opção inválida") 
            # <Digite o algoritmo da resolução do exercício escolhido 2...> 
        case 3: 
            print(""" 
            1 - FOR 
            2 -  WHILE 
            3 - WHILE TRUE 
            """) 
            opcao =  int(input("Escolha: ")) 
            if opcao == 1:
                cont=0
                for i in range(0,10,1):
                    if (v[i]%2)==1:
                        cont=cont+1
                print(f"{cont} números ímpares") 
                
            elif opcao == 2:
                i=0
                cont=0
                while i<10:
                    if (v[i]%2)==1:
                        cont=cont+1 
                    i=i+1
                print(f"{cont} números ímpares") 
                 
            elif opcao == 3:
                i=0
                cont=0
                while True:
                    if i>9:
                        break
                    if (v[i]%2)==1:
                        cont=cont+1
                    i=i+1
                print(f"{cont} números ímpares") 
                 
            else: 
                print("Opção inválida") 
            # <Digite o algoritmo da resolução do exercício  escolhido 3...> 
        case 4: 
            print(""" 
            1 - FOR 
            2 -  WHILE 
            3 - WHILE TRUE 
            """) 
            opcao =  int(input("Escolha: ")) 
            if opcao == 1: 
                v2=[0,0,0,0,0,0,0,0,0,0]
                aux=-1
                for i in range(0,10,1):
                    v2[i]=v[aux]
                    aux=aux-1    
                print(f"V1 = {v}\nV2={v2}")

            elif opcao == 2:
                v2=[0,0,0,0,0,0,0,0,0,0]
                aux=-1
                i=0
                while i<10:
                    v2[i]=v[aux]
                    aux=aux-1
                    i=i+1
                print(f"V1 = {v}\nV2={v2}")    
                
            elif opcao == 3:
                v2=[0,0,0,0,0,0,0,0,0,0]
                aux=-1
                i=0
                while True:
                    v2[i]=v[aux]
                    aux=aux-1
                    i=i+1
                    if i>9:
                        break
                print(f"V1 = {v}\nV2={v2}") 
                                    
            else: 
                print("Opção inválida") 
            # <Digite o algoritmo da resolução do exercício escolhido 4...> 

    print("0 - SAIR") 
    print("1 - Ex. 1 Exibir dados negativos")
    print("2 - Ex. 2 Dados menores que a média e negativos") 
    print("3 - Ex. 3 Número de elementos ímpares") 
    print("4 - Ex. 4 Segundo vetor com os elementos do primeiro vetor invertidos") 
               
    input("Pressione alguma tecla para continuar . . .  ") 
    

