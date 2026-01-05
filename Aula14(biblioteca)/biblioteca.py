import os  #importa o arquivo os pro meu programa
os.system("cls")

#Assumindo um padrão defaul nos parâmetros
def saudacao(usuario: str = "Vitor" , hora: int = 8) -> None:
    if hora < 12:
        msg="Bom dia"
    elif hora<18:
        msg="Boa tarde"
    else:
        msg="Boa Noite"
        
    print(f"{msg} {usuario} !")

#parametros *args
def soma_numeros(*args) -> float:  #o parâmetro *args vira uma "lista"
    soma=0
    for i in args:
        soma=soma+i
    return soma