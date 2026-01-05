import os
from datetime import date, datetime

#apenas a data de hoje
hoje=date.today()
print("Data de hoje: ", hoje)

agora=datetime.now()
print("Agora: ",agora)

#formatando datas - CONVERTE DATA EM STRING
os.system("cls")
print(agora.strftime("%d/%m/%Y")) #strftime -> converte uma data em uma string
print(agora.strftime("%H:%M:%S"))
print(agora.strftime("%A,%d de %B"))

#formatando datas - CONVERTE STRING EM DATA
os.system("cls")
texto="02/10/2025 11:06"
dt=datetime.strptime(texto, "%d/%m/%Y %H:%M")
print("Convertido: ", dt)

#operações com data e horas
os.system("cls")
from datetime import timedelta
amanha=hoje +timedelta(days=1,weeks=2)
ontem=hoje -timedelta(days=1)
print("Amanhã: ",amanha)
print("Ontem: ",ontem)

#diferenca entre datas
d1= date(2025,10,2)
d2= date(2026,1,15)
diferenca=d2-d1
print("diferenca em dias:", diferenca.days)