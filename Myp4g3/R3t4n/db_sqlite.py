"""
db_sqlite.py — Conexión y persistencia en SQLite (db.sqlite3)
=============================================================
Módulo dedicado para almacenar y verificar los datos ingresados
en el apartado de inicio de sesión dentro de db.sqlite3.
"""

import hashlib
import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db.sqlite3"


def get_connection():
    """Retorna una conexión a db.sqlite3 con row_factory habilitado."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Crea la tabla usuarios_login si aún no existe."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios_login (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                remember INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS favoritos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_email TEXT NOT NULL,
                moto_slug TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_email, moto_slug)
            )
            """
        )
        conn.commit()


def _hash_password(password: str, salt: bytes | None = None) -> str:
    """Genera un hash PBKDF2-HMAC-SHA256 con salt aleatorio."""
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}:{dk.hex()}"


def _verify_password(password: str, stored_hash: str) -> bool:
    """Verifica una contraseña contra el hash almacenado."""
    try:
        salt_hex, dk_hex = stored_hash.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        expected = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000).hex()
        return expected == dk_hex
    except ValueError:
        return False


def save_or_verify_user(email: str, password: str, remember: bool = False) -> tuple[bool, str]:
    """
    Si el correo no existe, registra el usuario en db.sqlite3.
    Si ya existe, verifica la contraseña y actualiza la preferencia 'remember'.
    Retorna (exito, mensaje).
    """
    init_db()
    email_norm = email.strip().lower()
    remember_int = 1 if remember else 0

    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, password_hash FROM usuarios_login WHERE email = ?",
            (email_norm,),
        ).fetchone()

        if row is None:
            password_hash = _hash_password(password)
            conn.execute(
                "INSERT INTO usuarios_login (email, password_hash, remember) VALUES (?, ?, ?)",
                (email_norm, password_hash, remember_int),
            )
            conn.commit()
            return True, f"Cuenta registrada y sesión iniciada para {email_norm}."

        if not _verify_password(password, row["password_hash"]):
            return False, "Contraseña incorrecta para este correo."

        conn.execute(
            "UPDATE usuarios_login SET remember = ? WHERE id = ?",
            (remember_int, row["id"]),
        )
        conn.commit()
        return True, f"¡Bienvenido de vuelta, {email_norm}!"


def register_user(email: str, password: str) -> tuple[bool, str]:
    """Registra una nueva cuenta en usuarios_login dentro de db.sqlite3."""
    init_db()
    email_norm = email.strip().lower()

    with get_connection() as conn:
        existing = conn.execute(
            "SELECT id FROM usuarios_login WHERE email = ?",
            (email_norm,),
        ).fetchone()

        if existing is not None:
            return False, "Este correo ya está registrado."

        password_hash = _hash_password(password)
        conn.execute(
            "INSERT INTO usuarios_login (email, password_hash, remember) VALUES (?, ?, 0)",
            (email_norm, password_hash),
        )
        conn.commit()
        return True, f"Cuenta creada para {email_norm}. Ya puedes iniciar sesión."


def verify_user(email: str, password: str, remember: bool = False) -> tuple[bool, str]:
    """Valida un usuario existente contra db.sqlite3."""
    init_db()
    email_norm = email.strip().lower()
    remember_int = 1 if remember else 0

    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, password_hash FROM usuarios_login WHERE email = ?",
            (email_norm,),
        ).fetchone()

        if row is None:
            return False, "No existe una cuenta con ese correo. Crea una cuenta primero."

        if not _verify_password(password, row["password_hash"]):
            return False, "Contraseña incorrecta para este correo."

        conn.execute(
            "UPDATE usuarios_login SET remember = ? WHERE id = ?",
            (remember_int, row["id"]),
        )
        conn.commit()
        return True, f"¡Bienvenido de vuelta, {email_norm}!"


def toggle_favorito(user_email: str, moto_slug: str) -> bool:
    """Agrega o quita una moto de favoritos para el usuario. Retorna True si quedó en favoritos."""
    init_db()
    email_norm = user_email.strip().lower()
    with get_connection() as conn:
        existing = conn.execute(
            "SELECT id FROM favoritos WHERE user_email = ? AND moto_slug = ?",
            (email_norm, moto_slug),
        ).fetchone()

        if existing:
            conn.execute("DELETE FROM favoritos WHERE id = ?", (existing["id"],))
            conn.commit()
            return False

        conn.execute(
            "INSERT INTO favoritos (user_email, moto_slug) VALUES (?, ?)",
            (email_norm, moto_slug),
        )
        conn.commit()
        return True


def get_favoritos(user_email: str) -> list[str]:
    """Retorna la lista de slugs de motos favoritas del usuario."""
    init_db()
    email_norm = user_email.strip().lower()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT moto_slug FROM favoritos WHERE user_email = ?",
            (email_norm,),
        ).fetchall()
        return [row["moto_slug"] for row in rows]

