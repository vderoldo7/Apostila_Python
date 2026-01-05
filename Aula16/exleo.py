import os 
os.system("cls")

alunos = [
    {"nome": "Ana", "notas": [8, 9, 10]},
    {"nome": "Bruno", "notas": [6, 7, 9]},
    {"nome": "Carla", "notas": [9, 9, 10]}
]
media = {}
 
for lista in alunos:
    media=sum(lista["notas"])/len(lista["notas"])
    print(media)