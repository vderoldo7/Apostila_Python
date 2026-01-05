import os
os.system("cls")

# ======= SUBALGORITMOS
# --- Pai e filho

def menor3numeros(n1: float, n2: float, n3: float) -> float:
    menor = n1
    if n2 < menor:
        menor = n2
    if n3 < menor:
        menor = n3
    return menor 

def mediacps(n1: float, n2: float, n3: float) -> float:
    return (n1 + n2 + n3 - menor3numeros(n1, n2, n3)) / 2

# ------- SUBALGORITMO ENCADEADO
# inicio da funcao media2notas
def media2notas(n1: float, n2: float) -> float:

    # inicio da funcao nota_valida
    def nota_valida(nota: float) -> float:
        # corpo da funcao nota_valida
        return nota >=0 and nota <= 10
    
    # corpo da funcao media2notas
    if nota_valida(n1) and nota_valida(n2):
        return (n1 + n2) / 2
    else:
        return -1


# PRINCIPAL

print(mediacps(9,2,10))
os.system("clear")

media = media2notas(10,55)

if media == -1: # uma das notas é invalida?
    print("Notas invalidas")
else:
    print(f"Media = {media}")