import os
os.system("cls")

dia=input("Digite o dia:")
match dia:
    case "Sábado" | "Domingo":
        print("Final de semana")
    case _: #o "_" é meio que o else, ou seja o "resto"
        print("Dia de semana")
