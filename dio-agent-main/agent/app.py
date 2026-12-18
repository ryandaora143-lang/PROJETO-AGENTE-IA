import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "acesso negado."

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()

    if resultado:
        return "acesso permitido"
    return "acesso negado."