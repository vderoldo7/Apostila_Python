import os
os.system("cls")
#Dicionário
#Coleção desordenada(sem índice) de um par de dados

#sintaxe
"""
<nomde do dicionário> = {
    "<key1>":<value1>,
    "<key2>":<value2>,
    "<keyN>":<keyN>
}
"""
#d = {}
#d =dict()
#Os dois acima criam um dicionário vazio

aluno = {
    "nome" : "Vitor",
    "Idade" : "18",
    "Curso" : "ADS"
}
print(aluno)
#Acessando os valores
print(aluno["nome"])
print(aluno.get("curso"))

#Alterar um value (valor)
aluno["nome"]="Vitor Deroldo"
#aluno["Idade"]=int(input("Idade"))

#Adicionar nova chave(key)
aluno["nota"]=9.5
print(aluno)

#Remover chave
os.system("cls")
print(aluno)
aluno.pop("curso")
print(aluno)
# ou del aluno["curso"]

#Principais métodos
print(aluno)
print(aluno.get("curso")) #"pega" o value na chave curso
print(aluno.keys()) #Mostra todas as chaves
print(aluno.values()) #Mostra todos os valores
print(aluno.items()) #Mostra cada chave + seu valor, cada um separado em tuplas
aluno.update({"nome":"ana"}) #Muda o valor da chave nome (Essa função não )
print(aluno.pop("curso"))
aluno.clear() #Apaga todos os elementos 
print(aluno)
#del aluno #Excluiu a variável

os.system("cls")
#Exibindo os campos
for n,k in enumerate(aluno.keys()):
    print(f"Campo {n}: {k}")
print()
#Exibindo os values
for n,k in enumerate(aluno.values()):
    print(f"Campo {n}: {k}")
#Exibindo os items
for n,k in aluno.items():
    print(f"Campo {n}: {k}")

# BÔNUS
turma={
    "aluno1":{"nome:":"Vitor","nota":10},
    "aluno2":{"nome:":"Caio","nota":10}
}
print(turma)
print(turma["aluno2"]["nota"])
os.system("cls")

#dicionário dentro da lista
l=[]
dic2={"nome:":"pedro","idade":"18"}
l.append(dic2)
print(l[0])



