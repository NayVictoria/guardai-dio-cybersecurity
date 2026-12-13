"""Exemplo didático (VULNERÁVEL) de autenticação com Python e SQLite.

Uso exclusivo para estudo defensivo em ambiente local e isolado.
Demonstra o risco de concatenar entradas do usuário diretamente em SQL.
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


def autenticar_usuario_vulneravel(
    conexao: sqlite3.Connection, username: str, password: str
) -> tuple[int, str, str] | None:
    """Autentica um usuário montando a consulta SQL por concatenação de strings.

    ATENÇÃO: Implementação propositalmente insegura apenas para fins didáticos.
    """
    cursor = conexao.cursor()
    # Vulnerabilidade: entrada do usuário concatenada diretamente na instrução SQL
    consulta = (
        "SELECT id, username, perfil FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(consulta)
    return cursor.fetchone()


if __name__ == "__main__":
    conn = criar_banco_ficticio()
    resultado = autenticar_usuario_vulneravel(conn, "ana_estudante", "SenhaFicticia123!")
    print("Login válido (ambiente de estudo):", resultado)
    conn.close()
