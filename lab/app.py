"""LABORATÓRIO LOCAL: login com consulta parametrizada (versão corrigida).

Uso exclusivamente didático. O banco é criado em memória a cada execução.
"""
import sqlite3


def criar_banco(caminho=":memory:"):
    conn = sqlite3.connect(caminho)
    conn.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha TEXT)"
    )
    conn.executemany(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        [("admin", "admin123"), ("maria", "s3nh@forte")],
    )
    return conn


def login(conn, usuario, senha):
    consulta = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(consulta, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Acesso liberado" if login(conn, usuario, senha) else "Usuário ou senha inválidos")
