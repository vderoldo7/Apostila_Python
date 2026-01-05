"""import os
import pandas as pd
#dados manipulados
dados = {
    "Nome": ["Edson", "Maria", "Ester", "Joana"],
    "Email":["Edson@gmail.com", "Maria@gmail.com", "Ester@gmail.com", "Joana@gmail.com"],
    "Cel": ["11989149441", "11989149444", "11989149443", "11989149442"]
}
 
#cria um dataframe com os dados
df = pd.DataFrame(dados)
 
#salva o DataFrame em um excel
df.to_excel("planilhas.xlsx", index=False)
 
#le a planilha do excel e joga em um DataFrame
df_lida = pd.read_excel("planilhas.xlsx")
 
print(df_lida)
 
"""