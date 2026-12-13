"""Exemplo didático (CORRIGIDO) de autenticação com Python e SQLite.

Uso exclusivo para estudo defensivo em ambiente local e isolado.
Utiliza consultas parametrizadas (placeholders '?') para separar código SQL de dados.
"""

import sqlite3


def criar_banco_ficticio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com dados fictícios de estudo."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )
    # Dados exclusivamente fictícios para laboratório educacional
    usuarios_ficticios = [
        ("ana_estudante", "SenhaFicticia123!", "estudante"),
        ("mentor_lab", "ChaveDemo456!", "admin"),
    ]
    cursor.executemany(
        "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
        usuarios_ficticios,
    )
    conexao.commit()
    return conexao


def autenticar_usuario_seguro(
    conexao: sqlite3.Connection, username: str, password: str
) -> tuple[int, str, str] | None:
    """Autentica um usuário utilizando consulta SQL parametrizada.

    Os valores de username e password são enviados separadamente como parâmetros,
    impedindo que caracteres especiais alterem a estrutura do comando SQL.
    """
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    if not username.strip() or not password:
        return None

    cursor = conexao.cursor()
    consulta = (
        "SELECT id, username, perfil FROM usuarios "
        "WHERE username = ? AND password = ?"
    )
    cursor.execute(consulta, (username, password))
    return cursor.fetchone()


if __name__ == "__main__":
    conn = criar_banco_ficticio()
    resultado = autenticar_usuario_seguro(conn, "ana_estudante", "SenhaFicticia123!")
    print("Login válido (ambiente de estudo):", resultado)
    conn.close()
