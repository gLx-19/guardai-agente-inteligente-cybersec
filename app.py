"""
Versao corrigida e validada (Etapa 3 do desafio) apos analise com o GuardiAI:
- Substituicao de concatenacao SQL por consulta parametrizada (?);
- Substituicao de senha em texto puro por hash PBKDF2-HMAC-SHA256 com salt;
- Validacao basica de tamanho/formato da entrada antes de consultar o banco.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes) -> str:
    derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 200_000)
    return derivado.hex()


def criar_banco_laboratorio() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
        """
    )
    salt = os.urandom(16)
    senha_inicial = os.environ.get("LAB_ADMIN_PASS", "SenhaForte#Lab2026")
    pwd_hash = gerar_hash_senha(senha_inicial, salt)
    cursor.execute(
        "INSERT INTO usuarios (username, password_hash, salt) VALUES (?, ?, ?)",
        ("admin_lab", pwd_hash, salt.hex()),
    )
    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    usuario = usuario.strip()
    if not usuario or not senha or len(usuario) > 64:
        return False

    cursor = conn.cursor()
    # CORRECAO: consulta parametrizada separa comando SQL dos dados informados
    cursor.execute(
        "SELECT password_hash, salt FROM usuarios WHERE username = ?",
        (usuario,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return False

    hash_salvo, salt_hex = registro
    hash_tentativa = gerar_hash_senha(senha, bytes.fromhex(salt_hex))
    return hmac.compare_digest(hash_salvo, hash_tentativa)


if __name__ == "__main__":
    conexao = criar_banco_laboratorio()
    user_input = input("Usuario: ")
    pass_input = input("Senha: ")
    if autenticar_usuario(conexao, user_input, pass_input):
        print("Login autorizado com consulta parametrizada.")
    else:
        print("Credenciais invalidas.")
