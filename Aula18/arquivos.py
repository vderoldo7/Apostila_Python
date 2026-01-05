import os
os.system("cls")
print("Arquivos texto")

#Podemos abrir, ler, gravar e escrever em arquivos textos
#Formas de abertura:
'''
'w' - write/escrita
'r' - read/leitura
'a' - append/edição
'x' - gravação exclusiva
'+' - ????
'''
"""
arquivo = open("dados.txt","w",encoding="utf-8") #open() -> abre um arquivo
arquivo.write("Salário do joão -> 452.78\n")
arquivo.close()
print("Arquivo gravado com sucesso")

arquivo = open("dados.txt","r",encoding="utf-8") #open() -> abre um arquivo
conteudo=arquivo.read()
print("Conteúdo do arquivo:")
print(conteudo)
arquivo.close()
print("Arquivo gravado com sucesso")

arquivo = open("dados.txt","a",encoding="utf-8") #open() -> abre um arquivo
arquivo.write("Salário do vitor -> 452000.78\n")
arquivo.close()
print("Arquivo gravado com sucesso")

arquivo = open("dados.txt","a",encoding="utf-8") #open() -> abre um arquivo
msg=input("Digite o conteúdo do arquivo: \n")
arquivo.write(msg+"\n")
arquivo.close()
print("Arquivo gravado com sucesso")
"""
nome_arquivo="dados3.txt"

arquivo2=open(nome_arquivo,"x",encoding="utf-8")
arquivo2.write("Vitor\n")
arquivo2.write("Deroldo\n")
arquivo2.close()
print("Arquivo fechado com sucesso")
"""
try:
    os.mkdir("c:\vitor2")
except FileExistsError:
    print("Arquivo já existe!")
else:
    arquivo2=open(nome_arquivo,"w",encoding="utf-8")
    arquivo2.write("Vitor\n")
    arquivo2.write("Deroldo\n")
    arquivo2.close()
    print("Arquivo fechado com sucesso")
"""