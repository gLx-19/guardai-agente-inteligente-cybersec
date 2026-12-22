"""
Exemplo inicial de laboratorio (ANTES da correcao) usado na Etapa 2 do desafio
para testar a deteccao de SQL Injection e senhas em texto puro pelo GuardiAI.
Banco SQLite local apenas em memoria (:memory:).
"""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin_lab', 'senha_teste_123')")
    conn.commit()
    return conn


def autenticar_vulneravel(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    cursor = conn.cursor()
    # FALHA PROPOSITAL DE LABORATORIO: concatenacao direta da entrada na string SQL
    query = f"SELECT id, username FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    return resultado is not None


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    user_input = input("Usuario: ")
    pass_input = input("Senha: ")
    if autenticar_vulneravel(conexao, user_input, pass_input):
        print("Login autorizado.")
    else:
        print("Credenciais invalidas.")
