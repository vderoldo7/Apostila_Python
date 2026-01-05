import os
os.system("cls")

#=====================================Área da função/procedimento
def ver_exame(te:list,nome_paciente):
    #Função que exibe o exame do paciente, passando uma tabela de exames(lista) e o nome do paciente para mostrar o exame 
    for e in te:
        if e["paciente"].lower() == nome_paciente.lower():
            print(f"Exame: {e['tipo']}")
            print(f"Data: {e['data']}")
            print("Resultados:")
            for k,v in e["resultado"].items():
                print(f"  {k}: {v}")
            print("-" * 30)

def mensagem(m:list) -> None:
    #Função que passa por parâmetro uma lista, cujo objetivo é adicionar nessa lista as mensagens do usuário ao médico 
    esc= 1
    while esc !=0:  
        os.system("cls")
        print("Envie uma mensagem ao médico abaixo: ")
        m.append(input("Digite o que quer escrever ao médico: "))
        print("Sua mensagem: ")
        for i, l in enumerate(m, start=1):
            print(f"{i}. {l}")
        print("\nMensagem enviada com sucesso! O médico entrará em contato com você assim que possível!")
        esc=int(input("Pressione qualquer NÚMERO se quiser escrever mais alguma coisa, caso não, digite 0 para sair :....."))

def registra_consulta(c:dict)->None:
    #Função que passa por parêmtro um dicionário de consultas, e adiciona os dados de uma única consulta nesse dicionário
    c["Hora"]=(input("Hora: "))
    c["Dia"]=int(input("Dia: "))
    while True:
        c["Mês"]=int(input("Mês (Em número!): "))
        if c["Mês"]>12 or c["Mês"]<1:
            print("Temos apenas 12 meses (1 ao 12) digite com coerência!")
        else:
            break

def add_tab(t:list,c:dict)->None:
    #Função que passa uma lista(tabela) e um dicionário, adicionando o dicionário na lista em forma de tabela
    t.append(c.copy())

def lista_consulta(t:list)->None:
    #Função que passa uma lista(tabela) e exibe mostrando cada informação de consulta (cada dict na lista era uma consulta diferente)
    print("Listando todas as consultas registradas:\n"+("-"*30))
    if not t:
        print("Nenhuma consulta marcada.")
    else:
        contador=1
        for c in t:
            print(f"{contador}. {c["Dia"]:02d}/{c["Mês"]:02d}/{c["Ano"]} às {c["Hora"]} horas")
            contador=contador+1

def remove_consulta(t:list)->None:
    #Função que passa uma lista (tabela) como parâmetro, e remove o índice que o usuário escolher
    lista_consulta(t)
    removedor=int(input("Qual consulta deseja cancelar? (Digite o número)"))
    t.pop(removedor-1)
    print("Consulta cancelada com sucesso!")

def alterar_consulta(t:list)->None:
    #Função que passa uma lista (tabela), exibe essa tabela, e pede pro usuário escolher qual índice irá alterar da tabela 
    lista_consulta(t)
    if not t:
        print("Nenhuma consulta marcada.")
    else:
        try:
            escolha = int(input("Qual consulta deseja alterar? ")) - 1
            if 0 <= escolha < len(tab_consulta):
                print("Digite os novos dados:")
                t[escolha]["Dia"] = int(input("Novo dia: "))
                while True:
                    t["Mês"]=int(input("Novo mês (Em número!): "))
                    if t["Mês"]>12 or t["Mês"]<1:
                        print("Temos apenas 12 meses (1 ao 12) digite com coerência!")
                    else:
                        break
                t[escolha]["Hora"] =(input("Novo horário: "))
                print("Consulta alterada com sucesso!")
            else:
                print("Opção inválida.")
        except ValueError:
            print("Digite um número válido!")

def cria_paciente(p:dict)->None:
    #Fun ção que passa um dict por parâmetro(Informações do paciente) e adiciona em suas keys, values
    p["Nome"]=(input("Nome: "))
    p["Data de nascimento"]=input("Data de nascimento: ")
    p["Idade"]=int(input("idade: "))
    p["Sexo"]=input("Sexo: ")
    p["CPF"]=input("CPF: ")
    p["Telefone"]=input("Telefone: ")
    p["Email"]=input("Email: ")
    p["Endereço"]=input("Endereço: ")

def listar_paciente(t:list)->None:
    #Função que passa uma lista(tabela) por parâmetro, e a exibe
    if not t:
        print("Nenhum paciente cadastrado.")
    else:
        contador=1
        for p in t:
            for k,v in p.items():
                print(f"{contador}. {k} : {v}")

def altera_cadastro(t: list) -> None:
    #Função que passa uma lista(tabela) por parâmetro, exibe a tabela, e o usuário escolhe qual índice (cadastro), deseja alterar
    print("Pacientes cadastrados:" + "-"*22)
    listar_paciente(t)  
    escolha = int(input("Qual cadastro deseja alterar? "))
    if escolha < 0 or escolha >= len(t):
        print("Cadastro inválido!")
        return
    paciente = t[escolha-1]
    informacao = input("Qual informação deseja alterar? ")
    if informacao not in paciente:
        print("Informação inválida!")
        return
    novo_valor = input(f"{informacao}: ")
    paciente[informacao] = novo_valor
    print("Cadastro alterado com sucesso!")

def remove_cadastro(t:list)->None:
    #Função que passa uma lista(tabela) por parâmetro e o usuário escolhe o índice que irá remover
    listar_paciente(t)
    removedor=int(input("Qual cadastro deseja cancelar? (Digite o número)"))
    t.pop(removedor-1)

consulta={"Hora":0.0,"Dia":0,"Mês":0,"Ano":2025}
tab_consulta=[]
mensagem_medico=[]
exame={  #Exame criado de forma fictícia por que não está conectado no banco de dados ainda, foi feito apenas para mostrar como seria sua exibição
    "id": 1,
    "paciente": "Paciente01",
    "tipo": "Hemograma",
    "data": "12/09/2025",
    "resultado": {
        "Hemoglobina": "14 g/dL",
        "Leucócitos": "7000 /mm³",
        "Plaquetas": "250000 /mm³"
    }
}
tab_exame=[]
paciente={"Nome":"","Data de nascimento":"","Idade":0,"Sexo": "","CPF": "","Telefone": "","Email": "","Endereço": ""}
tab_paciente=[]
def menu()->None:
    while True:
        os.system("cls")
        print("| AIDA - Assistente | \nComo posso ajudar? \n1 - Área de consultas \n2 - Ver resultados de exames \n3 - Enviar uma mensagem ao médico\n4 - Cadastro do paciente\n0 - Sair")
        escolha=int(input("Escolha: "))

        if escolha==1:
            while True:
                os.system("cls")
                print("1 - Marcar nova consulta\n2 - Listar consultas\n3 - Alterar consulta\n4 - Cancelar consulta\n0 - Voltar")
                escolha_consulta=int(input("Escolha: "))
                if escolha_consulta==1:
                    os.system("cls")
                    print("Agende sua consulta: ")
                    registra_consulta(consulta)
                    add_tab(tab_consulta,consulta)
                    print("Consulta Marcada!")
                    input("Aperte enter para continuar")
                elif escolha_consulta==2:
                    os.system("cls")
                    lista_consulta(tab_consulta)
                    input("Aperte enter para continuar")
                elif escolha_consulta==3:
                    os.system("cls")
                    alterar_consulta(tab_consulta)
                    input("Aperte enter para continuar")
                elif escolha_consulta==4:
                    os.system("cls")
                    remove_consulta(tab_consulta)
                    input("Aperte enter para continuar")
                elif escolha_consulta==0:
                    os.system("cls")
                    print("Voltando ao menu principal")
                    break
                else:
                    os.system("cls")
                    print("Escolha alguma opção coerente!")
                    continue
        elif escolha==2:
            os.system("cls")
            add_tab(tab_exame,exame)
            ver_exame(exame,tab_exame,"Paciente01") #Essa opção de exame no programa é apenas um teste
        elif escolha==3:
            os.system("cls")
            mensagem(mensagem_medico)
        elif escolha==4:
            os.system("cls")
            while True:
                print("1 - Cadastrar paciente\n2 - Informações do cadastro\n3 - Alterar informações\n4 - cancelar cadastro\n0 - Voltar")
                escolha_cadastro=int(input("Escolha: "))
                if escolha_cadastro==1:
                    os.system("cls")
                    cria_paciente(paciente)
                    add_tab(tab_paciente,paciente)
                    print("Paciente cadastrado com sucesso!")
                    input("Aperte enter para continuar")
                elif escolha_cadastro==2:
                    os.system("cls")
                    print("Informações do cadastro:"+("-"*24))
                    listar_paciente(tab_paciente)
                    input("Aperte enter para continuar")
                elif escolha_cadastro==3:
                    os.system("cls")
                    altera_cadastro(tab_paciente)
                    input("Aperte enter para continuar")
                elif escolha_cadastro==4:
                    os.system("cls")
                    remove_cadastro(tab_paciente)
                    input("Aperte enter para continuar")
                elif escolha_cadastro==0:
                    os.system("cls")
                    print("Voltando ao menu principal")
                    break
                else:
                    os.system("cls")
                    print("Escolha alguma opção coerente!")
                    continue
        elif escolha==0:
            os.system("cls")
            print("Obrigado por usar a assistente AIDA!")
            break
        else:
            os.system("cls")
            print("Escolha uma das 3 opções!")
            continue
        input("Pressione qualquer tecla para voltar ao menu principal:.....")
#=====================================Área do programa principal
menu()