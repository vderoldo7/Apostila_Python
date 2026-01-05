

escolha=1
while escolha != 0:
    import os
    os.system("cls")

    print("0 - SAIR") 
    print("13 - 10% de desconto na compra acima de R$ 5.000, e 7.5% entre os valores de R$ 1.000 até R$ 5.000") 
    print("16 - Qual dos 3 números é o maior") 
    print("20 - QUal o tipo de triângulo formado") 
    print("21 - Cálculo do INSS") 
    print("22 - Cáculo do Imposto de Renda") 
     
    escolha = int(input("Escolha: ")) 
     
    match escolha: 
        case 0: 
            print("Atividade finalizada!") 
        case 13: 
            compra=float(input("Valor da compra: "))
            if compra>5000:
                desconto=compra-(0.10*compra)
            else:
                if compra>=1000 and compra<=5000:
                    desconto=compra-(0.075*compra)
                else:
                    desconto=compra
            print(f"Valor original..... R$ {compra:.0f}")
            print(f"Desconto..... R$ {desconto:.0f}")

             
        case 16: 
            v1=float(input("Valor 1: "))
            v2=float(input("Valor 2: "))
            v3=float(input("Valor 3: "))
            if v1> v2 and v1 > v3:
                print(f"Valor {v1:.0f} é o maior")
            else:
                if v2> v3 and v2>v1:
                    print(f"Valor {v2:.0f} é o maior")
                else:
                    if v3>v1 and v3>v2:
                        print(f"Valor {v3:.0f} é o maior")
        case 20: 
            l1=float(input("Lado A: "))
            l2=float(input("Lado B: "))
            l3=float(input("Lado C: "))
            if (l1+l2)>l3:
                if l1==l2==l3:
                    print(f"Os lados {l1:.0f}, {l2:.0f} e {l3:.0f} formam um triângulo Equilátero!")
                else:
                    if l1==l2 or l1==l3 or l2==l3:
                        print(f"Os lados {l1:.0f}, {l2:.0f} e {l3:.0f} formam um triângulo Isóceles!")
                    else:
                        if l1!=l2 and l1!=l3 and l2!=l3:
                            print(f"Os lados {l1:.0f}, {l2:.0f} e {l3:.0f} formam um triângulo Escaleno!")
            else:
                print(f"Os lados {l1:.0f}, {l2:.0f} e {l3:.0f} não formam um triângulo!")
           
        case 21: 
            sal = float(input("Salário: "))

            if sal<0:
                print("Salário inválido!")
            else:
                if sal>=0 and sal<=1518.00:
                    inss= (0.075*sal) - 0   
                else:
                    if sal>=1518.01 and sal<=2793.88:
                        inss=(0.09*sal)-22.77
                    else:
                        if 2793.89>=sal and sal<=4190.83:
                            inss=(0.12*sal)-106.59
                        else:
                            if sal>=4190.84 and sal<=8157.41:
                                inss=(0.14*sal)-190.40
                            else:
                                teto=8157.41*0.14-190.40
                                inss=teto
            print(f"INSS: {inss:.0f}")
            
        case 22:
            sal=float(input("Digite seu salário: "))
            if sal>=0 and sal<=2259.20:
                IR=(0.0*sal)-0.0
            else:
                if sal>=2259.21 and sal<=2826.65:
                    IR=(0.075*sal)-169.44
                else:
                    if sal>=2826.66 and sal<=3751.05:
                        IR=(0.15*sal)-381.44
                    else:
                        if sal>=3751.06 and sal<=4664.68:
                            IR=(0.225*sal)-662.77
                        else:
                            IR=(0.275*sal)-896.00
            print(f"IR : R$ {IR:.2f}")
    escolha=input("Obrigado por usufruir do sistema!\nPressione alguma tecla para continuar:")
