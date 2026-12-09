"""Funciones para proteger y verificar contrasenas de docentes."""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES = 600_000


def generar_hash(contrasena: str) -> str:
    sal = secrets.token_bytes(16)
    derivada = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, ITERACIONES
    )
    return f"{ALGORITMO}${ITERACIONES}${sal.hex()}${derivada.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    if not isinstance(hash_guardado, str):
        return False
    try:
        algoritmo, iteraciones_texto, sal_hex, hash_hex = hash_guardado.split("$")
        iteraciones = int(iteraciones_texto)
        if algoritmo != ALGORITMO or not 1 <= iteraciones <= 2_000_000:
            return False
        sal = bytes.fromhex(sal_hex)
        esperado = bytes.fromhex(hash_hex)
    except ValueError:
        return False

    derivada = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, iteraciones
    )
    return hmac.compare_digest(derivada, esperado)
