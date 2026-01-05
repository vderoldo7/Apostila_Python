import os
os.system("cls")


# Abertura de arquivo modo '+' -> permite mais de uma operacao no arquivo
import os
os.system("clear")
arquivo = open("dados1tdspi.txt","r+", encoding="utf-8")
arquivo.write("Agora estou\n") # grava no arquivo
arquivo.write("utilizando o +\n") # grava no arquivo
arquivo.write("para manipular o arquivo\n") # grava no arquivo
arquivo.seek(0) # seek(n) -> posiciona o cursor na posição n
print("\nExibindo o arquivo:")
print(arquivo.read())
arquivo.close()

# Operador de contexto - with -> separa o bloco de manipulacao do arquivo. Fecha automaticamente o arquivo
with open("dados1tdspi.txt", "w+",encoding="utf-8") as arq:
    arq.write("Linha 1\n")
    arq.write("Linha 2\n")
    arq.write("Linha 3\n")
    arq.seek(0)
    print(arq.read())