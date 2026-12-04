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
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS custom_marcas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                emoji TEXT NOT NULL DEFAULT '🏍️',
                categoria TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                created_by TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS custom_motos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                marca_slug TEXT NOT NULL,
                nombre TEXT NOT NULL,
                categoria TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                velocidad TEXT NOT NULL,
                manejo TEXT NOT NULL,
                aceleracion TEXT NOT NULL DEFAULT '85',
                precio TEXT NOT NULL DEFAULT '$0',
                caracteristicas TEXT NOT NULL DEFAULT '',
                created_by TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS custom_offroad (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                categoria TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                velocidad TEXT NOT NULL,
                manejo TEXT NOT NULL,
                precio TEXT NOT NULL DEFAULT '$0',
                caracteristicas TEXT NOT NULL DEFAULT '',
                created_by TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS deleted_motos (
                slug TEXT PRIMARY KEY,
                deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS comparacion_comentarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_email TEXT NOT NULL,
                comentario TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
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


def _slugify(text: str) -> str:
    """Convierte un nombre en un slug limpio para URLs."""
    import re
    slug = re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")
    return slug or "item"


def add_custom_marca(nombre: str, emoji: str, categoria: str, descripcion: str, created_by: str) -> str:
    """Guarda una nueva marca personalizada y retorna su slug."""
    init_db()
    base_slug = _slugify(nombre)
    slug = base_slug
    with get_connection() as conn:
        idx = 2
        while conn.execute("SELECT 1 FROM custom_marcas WHERE slug = ?", (slug,)).fetchone():
            slug = f"{base_slug}-{idx}"
            idx += 1
        conn.execute(
            """
            INSERT INTO custom_marcas (slug, nombre, emoji, categoria, descripcion, created_by)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (slug, nombre.strip(), (emoji or "🏍️").strip(), categoria.strip(), descripcion.strip(), created_by),
        )
        conn.commit()
    return slug


def get_custom_marcas() -> list[dict]:
    """Retorna todas las marcas personalizadas."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM custom_marcas ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]


def get_custom_marca(slug: str) -> dict | None:
    """Retorna una marca personalizada por slug o None."""
    init_db()
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM custom_marcas WHERE slug = ?", (slug,)).fetchone()
        return dict(row) if row else None


def get_all_custom_motos() -> list[dict]:
    """Retorna todas las motos personalizadas de SQLite."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT m.*, cm.nombre AS marca_nombre
            FROM custom_motos m
            LEFT JOIN custom_marcas cm ON cm.slug = m.marca_slug
            ORDER BY m.id DESC
            """
        ).fetchall()
        return [dict(r) for r in rows]


def mark_moto_deleted(slug: str) -> None:
    """Registra una moto base como eliminada en SQLite."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO deleted_motos (slug) VALUES (?)",
            (slug.strip(),),
        )
        conn.commit()


def get_deleted_moto_slugs() -> set[str]:
    """Retorna el conjunto de slugs de motos base eliminadas en SQLite."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute("SELECT slug FROM deleted_motos").fetchall()
        return {r["slug"] for r in rows}


def get_comparacion_comentarios() -> list[dict]:
    """Retorna todos los comentarios de comparación ordenados del más reciente al más antiguo."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, user_email, comentario, created_at, updated_at FROM comparacion_comentarios ORDER BY id DESC"
        ).fetchall()
        return [dict(r) for r in rows]


def add_comparacion_comentario(user_email: str, comentario: str) -> None:
    """Agrega un nuevo comentario en la página de comparación."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO comparacion_comentarios (user_email, comentario) VALUES (?, ?)",
            (user_email.strip().lower(), comentario.strip()),
        )
        conn.commit()


def update_comparacion_comentario(comment_id: int, user_email: str, comentario: str) -> None:
    """Actualiza un comentario existente si pertenece al usuario."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE comparacion_comentarios
            SET comentario = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND user_email = ?
            """,
            (comentario.strip(), comment_id, user_email.strip().lower()),
        )
        conn.commit()


def delete_comparacion_comentario(comment_id: int, user_email: str) -> None:
    """Elimina un comentario si pertenece al usuario."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM comparacion_comentarios WHERE id = ? AND user_email = ?",
            (comment_id, user_email.strip().lower()),
        )
        conn.commit()


def add_custom_moto(
    marca_slug: str,
    nombre: str,
    categoria: str,
    descripcion: str,
    velocidad: str,
    manejo: str,
    aceleracion: str,
    precio: str,
    caracteristicas: str,
    created_by: str,
) -> str:
    """Guarda un nuevo vehículo personalizado dentro de una marca y retorna su slug."""
    init_db()
    base_slug = _slugify(nombre)
    slug = base_slug
    with get_connection() as conn:
        idx = 2
        while conn.execute("SELECT 1 FROM custom_motos WHERE slug = ?", (slug,)).fetchone():
            slug = f"{base_slug}-{idx}"
            idx += 1
        conn.execute(
            """
            INSERT INTO custom_motos
                (slug, marca_slug, nombre, categoria, descripcion, velocidad, manejo, aceleracion, precio, caracteristicas, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                slug,
                marca_slug,
                nombre.strip(),
                categoria.strip() or "Custom",
                descripcion.strip(),
                velocidad.strip() or "180 km/h",
                manejo.strip() or "80",
                aceleracion.strip() or "85",
                precio.strip() or "$0",
                caracteristicas.strip(),
                created_by,
            ),
        )
        conn.commit()
    return slug


def _format_custom_moto(row: sqlite3.Row) -> dict:
    """Adapta una fila de custom_motos al formato esperado por los templates de moto_detalle y marca_detalle."""
    d = dict(row)
    vel_num = "".join(c for c in str(d.get("velocidad", "")) if c.isdigit()) or "80"
    man_num = "".join(c for c in str(d.get("manejo", "")) if c.isdigit()) or "80"
    ace_num = "".join(c for c in str(d.get("aceleracion", "")) if c.isdigit()) or "85"
    return {
        "slug": d["slug"],
        "marca_slug": d["marca_slug"],
        "marca": d["marca_slug"].capitalize(),
        "nombre": d["nombre"],
        "categoria": d["categoria"],
        "precio": d["precio"],
        "velocidad": d["velocidad"],
        "velocidad_pct": min(int(vel_num), 100),
        "aceleracion": ace_num,
        "aceleracion_pct": min(int(ace_num), 100),
        "manejo": d["manejo"],
        "manejo_pct": min(int(man_num), 100),
        "descripcion": d["descripcion"],
        "caracteristicas": d["caracteristicas"],
        "badge": "Comunidad",
        "emoji": "🏍️",
        "is_custom": True,
    }


def get_custom_motos_by_marca(marca_slug: str) -> list[dict]:
    """Retorna los vehículos personalizados de una marca."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM custom_motos WHERE marca_slug = ? ORDER BY id DESC",
            (marca_slug,),
        ).fetchall()
        return [_format_custom_moto(r) for r in rows]


def get_custom_moto(slug: str) -> dict | None:
    """Retorna un vehículo personalizado por slug o None."""
    init_db()
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM custom_motos WHERE slug = ?", (slug,)).fetchone()
        return _format_custom_moto(row) if row else None


def add_custom_offroad(
    nombre: str,
    categoria: str,
    descripcion: str,
    velocidad: str,
    manejo: str,
    precio: str,
    caracteristicas: str,
    created_by: str,
) -> str:
    """Guarda un nuevo vehículo offroad personalizado y retorna su slug."""
    init_db()
    base_slug = _slugify(nombre)
    slug = base_slug
    with get_connection() as conn:
        idx = 2
        while conn.execute("SELECT 1 FROM custom_offroad WHERE slug = ?", (slug,)).fetchone():
            slug = f"{base_slug}-{idx}"
            idx += 1
        conn.execute(
            """
            INSERT INTO custom_offroad
                (slug, nombre, categoria, descripcion, velocidad, manejo, precio, caracteristicas, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                slug,
                nombre.strip(),
                categoria.strip() or "Offroad",
                descripcion.strip(),
                velocidad.strip() or "120 km/h",
                manejo.strip() or "80",
                precio.strip() or "$0",
                caracteristicas.strip(),
                created_by,
            ),
        )
        conn.commit()
    return slug


def get_custom_offroad() -> list[dict]:
    """Retorna todos los vehículos offroad personalizados."""
    init_db()
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM custom_offroad ORDER BY id DESC").fetchall()
        result = []
        for r in rows:
            d = dict(r)
            vel_digits = "".join(c for c in str(d.get("velocidad", "")) if c.isdigit())
            d["speed_num"] = int(vel_digits) if vel_digits else 120
            result.append(d)
        return result


def delete_custom_marca(slug: str) -> None:
    """Elimina una marca personalizada y todas las motos asociadas a ella."""
    init_db()
    with get_connection() as conn:
        conn.execute("DELETE FROM custom_motos WHERE marca_slug = ?", (slug,))
        conn.execute("DELETE FROM custom_marcas WHERE slug = ?", (slug,))
        conn.commit()


def delete_custom_moto(slug: str) -> None:
    """Elimina una moto personalizada por su slug."""
    init_db()
    with get_connection() as conn:
        conn.execute("DELETE FROM custom_motos WHERE slug = ?", (slug,))
        conn.commit()


def delete_custom_offroad(slug: str) -> None:
    """Elimina un vehículo offroad personalizado por su slug."""
    init_db()
    with get_connection() as conn:
        conn.execute("DELETE FROM custom_offroad WHERE slug = ?", (slug,))
        conn.commit()


def update_custom_marca(slug: str, nombre: str, emoji: str, categoria: str, descripcion: str) -> None:
    """Actualiza los datos de una marca personalizada."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE custom_marcas
            SET nombre = ?, emoji = ?, categoria = ?, descripcion = ?
            WHERE slug = ?
            """,
            (nombre.strip(), (emoji or "🏍️").strip(), categoria.strip(), descripcion.strip(), slug),
        )
        conn.commit()


def update_custom_moto(
    slug: str,
    nombre: str,
    categoria: str,
    descripcion: str,
    velocidad: str,
    manejo: str,
    aceleracion: str,
    precio: str,
    caracteristicas: str,
) -> None:
    """Actualiza los datos de una moto personalizada."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE custom_motos
            SET nombre = ?, categoria = ?, descripcion = ?, velocidad = ?, manejo = ?, aceleracion = ?, precio = ?, caracteristicas = ?
            WHERE slug = ?
            """,
            (
                nombre.strip(),
                categoria.strip() or "Custom",
                descripcion.strip(),
                velocidad.strip() or "180 km/h",
                manejo.strip() or "80",
                aceleracion.strip() or "85",
                precio.strip() or "$0",
                caracteristicas.strip(),
                slug,
            ),
        )
        conn.commit()


def update_custom_offroad(
    slug: str,
    nombre: str,
    categoria: str,
    descripcion: str,
    velocidad: str,
    manejo: str,
    precio: str,
    caracteristicas: str,
) -> None:
    """Actualiza los datos de un vehículo offroad personalizado."""
    init_db()
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE custom_offroad
            SET nombre = ?, categoria = ?, descripcion = ?, velocidad = ?, manejo = ?, precio = ?, caracteristicas = ?
            WHERE slug = ?
            """,
            (
                nombre.strip(),
                categoria.strip() or "Offroad",
                descripcion.strip(),
                velocidad.strip() or "120 km/h",
                manejo.strip() or "80",
                precio.strip() or "$0",
                caracteristicas.strip(),
                slug,
            ),
        )
        conn.commit()

