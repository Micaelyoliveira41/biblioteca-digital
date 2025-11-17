# app.py
import mysql.connector
from mysql.connector import Error
from db_config import DB_CONFIG
import sys

# ------------------------------- CONEXÃO -------------------------------
def get_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print("Erro ao conectar ao MySQL:", e)
        sys.exit(1)

# ------------------------------- TABELAS -------------------------------
def criar_tabelas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id_usuario INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS livros (
        id_livro INT AUTO_INCREMENT PRIMARY KEY,
        titulo VARCHAR(200) NOT NULL,
        autor VARCHAR(100),
        ano INT
    );
    """)

    conn.commit()
    cursor.close()
    conn.close()


# ------------------------------- FUNÇÕES USUÁRIOS -------------------------------
def cadastrar_usuario(nome, email):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = "INSERT INTO usuarios (nome, email) VALUES (%s, %s)"
        cursor.execute(sql, (nome, email))
        conn.commit()
        print("\n✔ Usuário cadastrado com sucesso!")
    except mysql.connector.IntegrityError:
        print("\n❌ ERRO: Este email já está cadastrado.")
    finally:
        cursor.close()
        conn.close()


def listar_usuarios():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios ORDER BY nome")
    usuarios = cursor.fetchall()

    cursor.close()
    conn.close()

    return usuarios


def atualizar_usuario(id_usuario, novo_nome, novo_email):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = "UPDATE usuarios SET nome=%s, email=%s WHERE id_usuario=%s"
        cursor.execute(sql, (novo_nome, novo_email, id_usuario))
        conn.commit()
        print("\n✔ Usuário atualizado com sucesso!")
    except mysql.connector.IntegrityError:
        print("\n❌ ERRO: Este email já existe em outro usuário.")
    finally:
        cursor.close()
        conn.close()


def excluir_usuario(id_usuario):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM usuarios WHERE id_usuario=%s", (id_usuario,))
    conn.commit()

    print("\n✔ Usuário excluído com sucesso!")

    cursor.close()
    conn.close()


# ------------------------------- FUNÇÕES LIVROS -------------------------------
def cadastrar_livro(titulo, autor, ano):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO livros (titulo, autor, ano) VALUES (%s, %s, %s)"
    cursor.execute(sql, (titulo, autor, ano))

    conn.commit()
    print("\n✔ Livro cadastrado com sucesso!")

    cursor.close()
    conn.close()


def listar_livros():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM livros ORDER BY titulo")
    livros = cursor.fetchall()

    cursor.close()
    conn.close()

    return livros


def buscar_livros_por_titulo(titulo):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM livros WHERE titulo LIKE %s", (f"%{titulo}%",))
    livros = cursor.fetchall()

    cursor.close()
    conn.close()

    return livros


def atualizar_livro(id_livro, novo_titulo, novo_autor, novo_ano):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "UPDATE livros SET titulo=%s, autor=%s, ano=%s WHERE id_livro=%s"
    cursor.execute(sql, (novo_titulo, novo_autor, novo_ano, id_livro))
    conn.commit()

    print("\n✔ Livro atualizado com sucesso!")

    cursor.close()
    conn.close()


def excluir_livro(id_livro):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM livros WHERE id_livro=%s", (id_livro,))
    conn.commit()

    print("\n✔ Livro excluído com sucesso!")

    cursor.close()
    conn.close()


# ------------------------------- MENU -------------------------------
def menu():
    criar_tabelas()

    while True:
        print("\n==============================")
        print("      BIBLIOTECA DIGITAL      ")
        print("==============================")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Atualizar usuário")
        print("4 - Excluir usuário")
        print("5 - Cadastrar livro")
        print("6 - Listar livros")
        print("7 - Buscar livro por título")
        print("8 - Atualizar livro")
        print("9 - Excluir livro")
        print("0 - Sair")
        escolha = input("\nEscolha uma opção: ")

        # -------- USUÁRIOS --------
        if escolha == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            cadastrar_usuario(nome, email)

        elif escolha == "2":
            usuarios = listar_usuarios()
            print("\n--- LISTA DE USUÁRIOS ---")
            for u in usuarios:
                print(f"{u['id_usuario']} - {u['nome']} - {u['email']}")

        elif escolha == "3":
            idu = input("ID do usuário: ")
            novo_nome = input("Novo nome: ")
            novo_email = input("Novo email: ")
            atualizar_usuario(idu, novo_nome, novo_email)

        elif escolha == "4":
            idu = input("ID do usuário para excluir: ")
            excluir_usuario(idu)

        # -------- LIVROS --------
        elif escolha == "5":
            titulo = input("Título: ")
            autor = input("Autor: ")
            ano = input("Ano: ")
            ano_int = int(ano) if ano.strip() else None
            cadastrar_livro(titulo, autor, ano_int)

        elif escolha == "6":
            livros = listar_livros()
            print("\n--- LISTA DE LIVROS ---")
            for l in livros:
                print(f"{l['id_livro']} - {l['titulo']} - {l['autor']} - {l['ano']}")

        elif escolha == "7":
            termo = input("Digite o título ou parte dele: ")
            resultados = buscar_livros_por_titulo(termo)
            print("\n--- RESULTADOS ---")
            for r in resultados:
                print(f"{r['id_livro']} - {r['titulo']} - {r['autor']} - {r['ano']}")

        elif escolha == "8":
            idl = input("ID do livro: ")
            novo_t = input("Novo título: ")
            novo_a = input("Novo autor: ")
            novo_ano = input("Novo ano: ")
            novo_ano_int = int(novo_ano) if novo_ano.strip() else None
            atualizar_livro(idl, novo_t, novo_a, novo_ano_int)

        elif escolha == "9":
            idl = input("ID do livro para excluir: ")
            excluir_livro(idl)

        elif escolha == "0":
            print("\nEncerrando sistema...")
            break

        else:
            print("\n❌ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
