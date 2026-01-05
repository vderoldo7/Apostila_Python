import os
import oracledb
import requests
import json
from datetime import datetime

# ---------------------- Conexão ----------------------
def conectar_bd() -> oracledb.Connection | None:
    """
    Conecta ao banco de dados Oracle.

    Retorna:
        conn (oracledb.Connection): Conexão com o banco.
        None: Caso haja erro na conexão.
    """
    try:
        conn = oracledb.connect(
            user="RM565537",
            password="050607",
            dsn="oracle.fiap.com.br:1521/ORCL"
        )
        return conn
    except Exception as e:
        print("Erro ao conectar no BD:", e)
        return None


def criar_json_usuario(lista_usuario: list) -> None:
    """
    Recebe uma lista de usuarios e pergunta ao usuário se deseja
    exportar os dados para um arquivo JSON.

    Args:
        lista_usuario (list): Lista de tuplas com dados dos usuários.
    """
    escolha = input("\nExportar para JSON (s/n)? ").lower()
    while escolha not in ["s", "n"]:
        escolha = input("Inválido! Digite apenas (s/n): ").lower()

    if escolha == "s":
        lista_json = []
        for p in lista_usuario:
            lista_json.append({
                "id_usuario": p[0],
                "nome": p[1],
                "email": p[2],
                "tipo": p[4],
                "idade": p[5],
                "gênero": p[6],
            })

        nome_json = input("Nome do arquivo JSON: ")
        with open(nome_json + ".json", "w", encoding="utf-8") as f:
            json.dump(lista_json, f, ensure_ascii=False, indent=4)
        print(f"\nArquivo JSON criado: {nome_json}.json")


def criar_json_mensagem(lista_mensagem: list) -> None:
    """
    Recebe uma lista de mensagem e pergunta ao usuário se deseja
    exportar os dados para um arquivo JSON.

    Args:
        lista_mensagem (list): Lista de tuplas com dados das mensagens.
    """
    escolha = input("\nExportar para JSON (s/n)? ").lower()
    while escolha not in ["s", "n"]:
        escolha = input("Inválido! Digite (s/n): ").lower()

    if escolha == "s":
        lista_json = []
        for p in lista_mensagem:
            lista_json.append({
                "id": p[0],
                "título": p[1],
                "mensagem": p[2],
                "tipo da mensagem": p[3],
                "data de envio": str(p[4])
            })

        nome_json = input("Nome do arquivo JSON: ")
        with open(nome_json + ".json", "w", encoding="utf-8") as f:
            json.dump(lista_json, f, ensure_ascii=False, indent=4)
        print(f"\nArquivo JSON criado: {nome_json}.json")

def criar_json_sessao(lista_sessoes: list) -> None:
    """
    Recebe uma lista das sessões e pergunta ao usuário se deseja
    exportar os dados para um arquivo JSON.

    Args:
        lista_sessoes (list): Lista de tuplas com dados das sessões.
    """
    escolha = input("\nExportar para JSON (s/n)? ").lower()
    while escolha not in ["s", "n"]:
        escolha = input("Inválido! Digite (s/n): ").lower()

    if escolha == "s":
        lista_json = []
        for p in lista_sessoes:
            lista_json.append({
                "id": p[0],
                "paciente": p[1],
                "data": str(p[2]),
                "humor": p[3],
            })

        nome_json = input("Nome do arquivo JSON: ")
        with open(nome_json + ".json", "w", encoding="utf-8") as f:
            json.dump(lista_json, f, ensure_ascii=False, indent=4)
        print(f"\nArquivo JSON criado: {nome_json}.json")
def criar_json_atividade(lista_atividade: list) -> None:
    """
    Recebe uma lista das atividades e pergunta ao usuário se deseja
    exportar os dados para um arquivo JSON.

    Args:
        lista_atividade (list): Lista de tuplas com dados das atividades.
    """
    escolha = input("\nExportar para JSON (s/n)? ").lower()
    while escolha not in ["s", "n"]:
        escolha = input("Inválido! Digite (s/n): ").lower()

    if escolha == "s":
        lista_json = []
        for p in lista_atividade:
            lista_json.append({
                "id": p[0],
                "nome": p[1],
                "descrição": p[2],
                "categoria": p[3],
                "duração": p[4]
            })

        nome_json = input("Nome do arquivo JSON: ")
        with open(nome_json + ".json", "w", encoding="utf-8") as f:
            json.dump(lista_json, f, ensure_ascii=False, indent=4)
        print(f"\nArquivo JSON criado: {nome_json}.json")
# ---------------------- Funções Mensagem de apoio ----------------------
def cadastrar_mensagem(conn, cursor) -> None:
    """
    Solicita informações do paciente para escrever uma mensagem de apoio
    """
    try:
        print("----- CADASTRAR MENSAGEM -----")

        # Validação do título
        titulo = input("Título da mensagem: ").strip()
        while not titulo:
            print("Título não pode estar vazio!")
            titulo = input("Título da mensagem: ").strip()

        # Validação da mensagem
        mensagem = input("Digite sua mensagem: ").strip()
        while not mensagem:
            print("Mensagem não pode estar vazia!")
            mensagem = input("Digite sua mensagem: ").strip()

        # Validação do tipo da mensagem
        tipo_mensagem = input("Tipo da mensagem: ").strip()
        while not tipo_mensagem:
            print("tipo da mensagem não pode estar vazia!")
            tipo_mensagem = input("Tipo da mensagem: ").strip()
        # Data da mensagem
        data_envio_mensagem=datetime.now().strftime("%d/%m/%Y")

        # Validação do ID
        id_usuario=input("Id do usuário que mandará a mensagem: ").strip()
        while not id_usuario:
            print("Preencha esse campo! Algum usuário tem que mandar mensagem")
        # Inserção no banco de dados
        sql = """INSERT INTO T_MENSAGEM_APOIO 
                 (titulo, conteudo, tipo_mensagem, data_envio,id_usuario)
                 VALUES (:1, :2, :3, TO_DATE(:4, 'DD/MM/YYYY'))"""
        cursor.execute(sql, (titulo, mensagem, tipo_mensagem, data_envio_mensagem,id_usuario))
        conn.commit()

        print("##### Mensagem cadastrada com sucesso! #####")

    except Exception as e:
        print("Erro ao cadastrar paciente:", e)


def listar_mensagem(cursor) -> list | None:
    """
    Lista todas as mensagem cadastradas no banco de acordo com o tipo da mensagem que o usuário quer.

    Retorna:
        list: Lista de tuplas com os dados das mensagens.
        None: Se não houver mensagens com o tipo que o usuário quiser.
    """
    try:
        tipo_mensagem=input("Tipo da mensagem (Se quiser, digite apenas um pouco do tipo): ").strip()
        while not tipo_mensagem:
            print("Digite o tipo da mensagem!")
            tipo_mensagem=input("Tipo da mensagem (Se quiser, digite apenas um pouco do tipo): ").strip()
        
        cursor.execute(f"SELECT * FROM T_MENSAGEM_APOIO WHERE tipo_mensagem like '{tipo_mensagem}%' ORDER BY id_mensagem")
        data = cursor.fetchall()

        if not data:
            print("Nenhuma mensagem com esse tipo cadastrada!")
            return None

        print("---- LISTA DE MENSAGENS ----")
        for p in data:
            print(f"ID: {p[0]} | Título: {p[1]} | Conteúdo: {p[2]} | Tipo da mensagem: {p[3]} | Data de envio {p[4]}")
        return data
    except Exception as e:
        print("Erro ao listar mensagem:", e)

def listar_mensagem_todos(cursor) -> list | None:
    """
    Lista todas as mensagem.

    Retorna:
        list: Lista de tuplas com os dados das mensagens.
        None: Se não houver mensagens com o tipo que o usuário quiser.
    """
    try:
        cursor.execute(f"SELECT * FROM T_MENSAGEM_APOIO ORDER BY id_mensagem")
        data = cursor.fetchall()

        if not data:
            print("Nenhuma mensagem com esse tipo cadastrada!")
            return None

        print("---- LISTA DE MENSAGENS ----")
        for p in data:
            print(f"ID: {p[0]} | Título: {p[1]} | Conteúdo: {p[2]} | Tipo da mensagem: {p[3]} | Data de envio {p[4]}")
        return data
    except Exception as e:
        print("Erro ao listar mensagem:", e)

def alterar_mensagem(conn, cursor) -> None:
    """
    Permite alterar um campo específico de uma mensagem existente.
    """
    listar_mensagem_todos(cursor)
    try:
        id_mensagem = input("Digite o ID da mensagem que quer atualizar: ")

        campo = input("Campo para alterar (Título,Mensagem,Tipo da mensagem): ").lower()
        while campo not in ["título", "mensagem", "tipo da mensagem"]:
            campo = input("Campo inválido! Digite de novo: ").lower()
        if campo == "título":
            campo="titulo"

        elif campo == "mensagem":
            campo="conteudo"

        elif campo == "tipo da mensagem":
            campo="tipo_mensagem"

        novo_valor = input("Novo valor: ").strip()
        while not novo_valor:
            novo_valor = input("Valor não pode ser vazio! Novo valor: ").strip()

        sql = f"UPDATE T_MENSAGEM_APOIO SET {campo} = :1 WHERE id_mensagem = :2"
        cursor.execute(sql, (novo_valor, id_mensagem))
        conn.commit()

        print("Menagem alterado com sucesso!")

    except Exception as e:
        print("Erro ao alterar paciente:", e)


def excluir_mensagem(conn, cursor) -> None:
    """
    Remove uma mensagem do banco de dados.
    """
    listar_mensagem_todos(cursor)
    try:
        id_mensagem = input("Digite o ID da mensagem para remover: ")
        cursor.execute("DELETE FROM T_MENSAGEM_APOIO WHERE id_mensagem = :1", (id_mensagem,))
        conn.commit()
        print("Mensagem removido com sucesso!")
    except Exception as e:
        print("Erro ao remover mensagem:", e)

# ---------------------- Funções Sessões ----------------------
def marcar_sessão(conn, cursor) -> None:
    """
    Marca uma nova sessão para um usuário existente.
    """
    try:
        print("----- MARCAR SESSÃO -----")
        id_usuario = input("ID do usuario: ")

        # Validação da data
        while True:
            try:
                dia = int(input("Dia (1-31): "))
                if 1 <= dia <= 31:
                    break
                print("Dia inválido!")
            except:
                print("Digite um número válido!")

        # Validação do mês
        while True:
            try:
                mes = int(input("Mês (1-12): "))
                if 1 <= mes <= 12:
                    break
                print("Mês inválido!")
            except:
                print("Digite um número válido!")

        # Validação da hora
        while True:
            hora = input("Hora (HH:MM): ")
            try:
                datetime.strptime(hora, "%H:%M")
                break
            except:
                print("Formato inválido!")

        # Combina data e hora e insere no banco
        data_str = f"{dia}/{mes}/2025 {hora}"
        data_sessao = datetime.strptime(data_str, "%d/%m/%Y %H:%M")

        humor_sessao=input("Digite o humor da sessao: ")
        while not humor_sessao:
            print("Humor da sessao não pode estar vazio!")
            humor_sessao=input("Digite o humor da sessao: ")

        observacao=input("Digite alguma observação caso deseje: ")

        if observacao=="":
            observacao="Nenhuma"

        sql = """INSERT INTO T_SESSAO_EMOCIONAL (data_sessao,humor_sessao,observacoes,id_usuario)
                 VALUES (:1, :2, :3, :4)"""
        cursor.execute(sql, (data_sessao,humor_sessao,observacao,id_usuario))
        conn.commit()
        print("Consulta marcada com sucesso!")

    except Exception as e:
        print("Erro ao marcar consulta:", e)


def listar_sessoes(cursor) -> list | None:
    """
    Lista todas as sessoes agendadas.

    Retorna:
        list: Lista de tuplas com dados das sessoes.
        None: Se não houver consultas.
    """
    try:
        cursor.execute("""
            SELECT c.id_sessao, u.nome_usuario, TO_CHAR(c.data_sessao, 'DD/MM/YYYY HH24:MI'), c.humor_sessao
            FROM T_SESSAO_EMOCIONAL c
            JOIN T_USUARIO u ON c.id_usuario = u.id_usuario
            ORDER BY c.data_sessao
        """)
        data = cursor.fetchall()

        if not data:
            print("Nenhuma sessão marcada!")
            return None

        print("---- SESSÕES ----")
        for c in data:
            print(f"ID: {c[0]} | Paciente: {c[1]} | Data/Hora: {c[2]} | Humor da sessão: {c[3]}")
        return data
    except Exception as e:
        print("Erro ao listar consultas:", e)


def alterar_sessao(conn, cursor) -> None:
    """
    Permite alterar a data ou hora de uma sessao existente.
    """
    listar_sessoes(cursor)
    try:
        id_sessao = input("ID da sessao: ")
        escolha = input("Alterar data ou hora? ").lower()
        while escolha not in ["data", "hora"]:
            escolha = input("Inválido! Digite 'data' ou 'hora': ").lower()

        if escolha == "data":
            while True:
                nova_data = input("Nova data (dd/mm/yyyy): ")
                try:
                    datetime.strptime(nova_data, "%d/%m/%Y")
                    break
                except:
                    print("Data inválida!")

            hora_atual = input("Hora atual da consulta (HH:MM): ")
            nova_datahora = f"{nova_data} {hora_atual}"
            data_nova = datetime.strptime(nova_datahora, "%d/%m/%Y %H:%M")

            cursor.execute(
                "UPDATE T_SESSAO_EMOCIONAL SET data_sessao = :1 WHERE id_sessao = :2",
                (data_nova, id_sessao)
            )

        else:
            while True:
                nova_hora = input("Nova hora (HH:MM): ")
                try:
                    datetime.strptime(nova_hora, "%H:%M")
                    break
                except:
                    print("Hora inválida!")

            data_atual = input("Data atual (dd/mm/yyyy): ")
            nova_datahora = f"{data_atual} {nova_hora}"
            hora_nova = datetime.strptime(nova_datahora, "%d/%m/%Y %H:%M")

            cursor.execute(
                "UPDATE T_SESSAO_EMOCIONAL SET data_sessao = :1 WHERE id_sessao = :2",
                (hora_nova, id_sessao)
            )

        conn.commit()
        print("Sessao alterada com sucesso!")

    except Exception as e:
        print("Erro ao alterar sessao:", e)


def cancelar_sessao(conn, cursor) -> None:
    """
    Cancela uma consulta existente.
    """
    listar_sessoes(cursor)
    try:
        id_sessao = input("ID da sessão para cancelar: ")
        cursor.execute("DELETE FROM T_SESSAO_EMOCIONAL WHERE id_sessao = :1", (id_sessao,))
        conn.commit()
        print("Sessão cancelada!")
    except Exception as e:
        print("Erro:", e)

# ---------------------- Funções usuário ----------------------
def cadastrar_usuário(conn, cursor) -> None:
    """
    Solicita informações do usuário, valida entradas
    e cadastra no banco de dados.
    """
    try:
        print("----- CADASTRAR USUÁRIO -----")

        # Validação de nome
        nome = input("Nome: ").strip()
        while not nome:
            print("Nome não pode estar vazio!")
            nome = input("Nome: ").strip()

        
        # Validação de idade
        while True:
            try:
                idade = int(input("Idade: "))
                if idade > 0:
                    break
                print("Idade deve ser maior que 0!")
            except:
                print("Digite um número válido!")

        # Validação de sexo
        sexo = input("Sexo (M ou F): ").upper()
        while sexo not in ["M", "F"]:
            print("Digite apenas M ou F!")
            sexo = input("Sexo (M ou F): ").upper()

        # Validando tipo usuario
        tipo=input("Seu tipo de problema (Ex: Ansiedade)").strip()
        while not tipo:
            print("Preencha o tipo de problema!")
            tipo=input("Digite seu tipo: ").strip()

        # Validação de email
        email = input("Email: ").strip()
        while "@" not in email or "." not in email:
            print("Email inválido!")
            email = input("Email: ").strip()
        
        # Validação da senha
        senha = input("Senha: ").strip()
        while not senha:
            print("Digite a senha!")
            senha = input("Senha: ").strip()

        # Inserção no banco de dados
        sql = """INSERT INTO T_USUARIO 
                 (nome_usuario,email_usuario,senha_usuario,tipo_usuario,idade_usuario,genero_usuario)
                 VALUES (:1, :2, :3, :4, :5, :6)"""
        cursor.execute(sql, (nome,email,senha,tipo,idade,sexo))
        conn.commit()

        print("##### Usuário cadastrado com sucesso! #####")

    except Exception as e:
        print("Erro ao cadastrar usuário:", e)

def listar_usuario(cursor) -> list | None:
    """
    Lista todos os usuários cadastrados no banco.

    Retorna:
        list: Lista de tuplas com os dados dos usuários.
        None: Se não houver pacientes.
    """
    try:
        cursor.execute("SELECT * FROM T_USUARIO ORDER BY id_usuario")
        data = cursor.fetchall()

        if not data:
            print("Nenhum usuário cadastrado!")
            return None

        print("---- LISTA DE USUÁRIOS ----")
        for p in data:
            print(f"ID: {p[0]} | Nome: {p[1]} | E-mail: {p[2]} | Tipo: {p[4]}| Idade: {p[5]} anos")
        return data
    except Exception as e:
        print("Erro ao listar usuários:", e)


def alterar_usuario(conn, cursor) -> None:
    """
    Permite alterar um campo específico de um usuário existente.
    """
    listar_usuario(cursor)
    try:
        id_usuario = input("Digite o ID do usuário: ")

        campo = input("Campo para alterar (nome, idade, email, tipo): ").lower()
        while campo not in ["nome", "idade", "email", "tipo"]:
            campo = input("Campo inválido! Digite de novo: ").lower()

        if campo=="nome":
            campo="nome_usuario"
        elif campo=="idade":
            campo="idade_usuario"
        elif campo=="email":
            campo="email_usuario"
        elif campo=="tipo":
            campo="tipo_usuario"

        novo_valor = input("Novo valor: ").strip()
        while not novo_valor:
            novo_valor = input("Valor não pode ser vazio! Novo valor: ").strip()

        sql = f"UPDATE T_USUARIO SET {campo} = :1 WHERE id_usuario = :2"
        cursor.execute(sql, (novo_valor, id_usuario))
        conn.commit()

        print("Usuário alterado com sucesso!")

    except Exception as e:
        print("Erro ao alterar usuário:", e)


def excluir_usuario(conn, cursor) -> None:
    """
    Remove um usuário do banco de dados.
    """
    listar_usuario(cursor)
    try:
        id_usuario = input("Digite o ID do usuário para remover: ")
        cursor.execute("DELETE FROM T_USUARIO WHERE id_usuario = :1", (id_usuario,))
        conn.commit()
        print("Usuário removido com sucesso!")
    except Exception as e:
        print("Erro ao remover Usuário:", e)

# ---------------------- Funções atividade usuário ----------------------

def marcar_atividade(conn, cursor) -> None:
    """
    Marca uma nova atividade para um usuário existente.
    """
    try:
        print("----- MARCAR ATIVIDADE -----")

        # Valida o nome
        nome=input("Digite da atividade: ").strip()
        while not nome:
            print("Não deixe o nome em branco!")
            nome=input("Digite da atividade: ").strip()
        
        # Valida a descrição do usuário
        descricao=input("Descrição: ").strip()
        while not descricao:
            print("Não deixe a descricao em branco!")
            descricao=input("Descrição: ").strip()
        
        # Valida a categoria da atividade
        categoria=input("Categoria: ").strip()
        while not categoria:
                print("Não deixe a categoria em branco!")
                categoria=input("Categoria: ").strip()
            
        duracao=1
        sql = """INSERT INTO T_ATIVIDADE_BEM_ESTAR (nome,descricao,categoria,duracao)
                 VALUES (:1, :2, :3, :4)"""
        cursor.execute(sql, (nome,descricao,categoria,duracao))
        conn.commit()
        print("Consulta marcada com sucesso!")

    except Exception as e:
        print("Erro ao marcar consulta:", e)


def listar_atividade(cursor) -> list | None:
    """
    Lista todas as atividades agendadas.

    Retorna:
        list: Lista de tuplas com dados das atividades.
        None: Se não houver consultas.
    """
    try:
        cursor.execute("""
            SELECT * FROM T_ATIVIDADE_BEM_ESTAR 
        """)
        data = cursor.fetchall()

        if not data:
            print("Nenhuma atividade marcada!")
            return None

        print("---- ATIVIDADES ----")
        for c in data:
            print(f"ID: {c[0]} | Nome: {c[1]} | Descrição: {c[2]} | Categoria: {c[3]} | Duração: {c[4]} hora(s)")
        return data
    except Exception as e:
        print("Erro ao listar atividade:", e)


def alterar_atividade(conn, cursor) -> None:
    """
    Permite alterar a categoria de uma atividade existente.
    """
    listar_atividade(cursor)
    try:
        id_atividade = input("ID da atividade: ")
        nova_categoria=input("Digite a nova categoria da atividade: ").strip()
        while not nova_categoria:
            print("Preencha a nova categoria!")
            nova_categoria=input("Digite a nova categoria da atividade: ").strip()

        cursor.execute(
            "UPDATE T_ATIVIDADE_BEM_ESTAR SET categoria = :1 WHERE id_atividade = :2",
            (nova_categoria, id_atividade)
        )

        conn.commit()
        print("Atividade alterada com sucesso!")

    except Exception as e:
        print("Erro ao alterar atividade:", e)


def cancelar_atividade(conn, cursor) -> None:
    """
    Cancela uma atividade existente.
    """
    listar_atividade(cursor)
    try:
        id_atividade = input("ID da atividade para cancelar: ")
        cursor.execute("DELETE FROM T_ATIVIDADE_BEM_ESTAR WHERE id_atividade = :1", (id_atividade,))
        conn.commit()
        print("Atividade cancelada!")
    except Exception as e:
        print("Erro:", e)



# ---------------------- Programa Principal ----------------------
def menu() -> None:
    """
    Menu principal do sistema, permite acessar Mensagens, Sessões,
    Cadastro de usuários e cadastro de atividades.
    """
    os.system("cls")
    conn = conectar_bd()
    if not conn:
        exit()

    cursor = conn.cursor()

    while True:
        os.system("cls")
        print("""
============================
MIDLINK - Assistente de Saúde Mental
============================
1 - Área de Mensagem de Apoio Simples
2 - Área de Sessão emocional
3 - Área de Usuário
4 - Área de Atividade Bem Estar
0 - Sair
""")
        escolha = input("Escolha: ")

        # Menu de Mensagens
        if escolha == "1":
            os.system("cls")
            print("""
1 - Escrever mensagem
2 - Ver mensagem
3 - Alterar mensagem
4 - Excluir mensagem
0 - Voltar
""")
            op = input("Escolha: ")
            match op:
                case "1": cadastrar_mensagem(conn, cursor)
                case "2": 
                    lista = listar_mensagem(cursor)
                    if lista:
                        criar_json_mensagem(lista)
                case "3": alterar_mensagem(conn, cursor)
                case "4": excluir_mensagem(conn, cursor)
                case "0": continue
                case _: print("Opção inválida!")

        # Menu Sessões
        elif escolha == "2":
            os.system("cls")
            print("""
1 - Marcar sessão
2 - Ver sessão
3 - Alterar sessão
4 - Excluir sessão
0 - Voltar
""")
            op = input("Escolha: ")
            match op:
                case "1": marcar_sessão(conn, cursor)
                case "2": 
                    lista = listar_sessoes(cursor)
                    if lista:
                        criar_json_sessao(lista)
                case "3": alterar_sessao(conn, cursor)
                case "4": cancelar_sessao(conn, cursor)
                case "0": continue
                case _: print("Opção inválida!")

        # Menu Usuário
        elif escolha == "3":
            os.system("cls")
            print("""
1 - Cadastrar usuário
2 - Ver usuário
3 - Alterar usuário
4 - Excluir usuário
0 - Voltar
""")
            op = input("Escolha: ")
            match op:
                case "1": cadastrar_usuário(conn, cursor)
                case "2": 
                    lista = listar_usuario(cursor)
                    if lista:
                        criar_json_usuario(lista)
                case "3": alterar_usuario(conn, cursor)
                case "4": excluir_usuario(conn, cursor)
                case "0": continue
                case _: print("Opção inválida!")


        # Menu Atividades
        elif escolha == "4":
            os.system("cls")
            print("""
1 - Marcar atividade
2 - Listar atividade
3 - Alterar atividade
4 - Remover atividade
0 - Voltar
""")
            op = input("Escolha: ")
            match op:
                case "1": marcar_atividade(conn, cursor)
                case "2": 
                    lista = listar_atividade(cursor)
                    if lista:
                        criar_json_atividade(lista)
                case "3": alterar_atividade(conn, cursor)
                case "4": cancelar_atividade(conn, cursor)
                case "0": continue
                case _: print("Opção inválida!")

        # Sair
        elif escolha == "0":
            print("\nObrigado por usar o MIDLINK!")
            break

        else:
            print("Opção inválida!")

        input("\nPressione ENTER para continuar...")

# Início do programa
menu()
