import sqlite3
import hmac
import hashlib

# Hash fictício para equalizar o tempo de resposta quando o usuário não existe
_DUMMY_SALT = b"\x00" * 16


def _hash_senha(senha: str, salt: bytes) -> bytes:
    # scrypt (stdlib): resistente a força bruta. Alternativas: argon2-cffi ou bcrypt.
    return hashlib.scrypt(senha.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)


def criar_hash(senha: str) -> tuple[bytes, bytes]:
    """Use no cadastro/migração: retorna (salt, hash) para gravar no banco."""
    import os
    salt = os.urandom(16)
    return salt, _hash_senha(senha, salt)


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado"

1
with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT senha_salt, senha_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()

if resultado:
        salt, hash_armazenado = resultado
else:
        
        salt, hash_armazenado = _DUMMY_SALT, b""

hash_calculado = _hash_senha(senha, salt)

    # Comparação em tempo constante contra timing attacks
if resultado and hmac.compare_digest(hash_calculado, hash_armazenado):
return "Acesso permitido"
return "Acesso negado"