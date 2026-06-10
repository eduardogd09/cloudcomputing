from __future__ import annotations

import os
import ssl
from contextlib import contextmanager
from decimal import Decimal
from typing import Iterator

import pymysql
from pymysql.cursors import DictCursor


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def get_connection():
    return pymysql.connect(
        host=_required_env("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=_required_env("DB_USER"),
        password=_required_env("DB_PASSWORD"),
        database=_required_env("DB_NAME"),
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=False,
        ssl={"check_hostname": False, "verify_mode": ssl.CERT_NONE},
    )


@contextmanager
def db_cursor() -> Iterator[DictCursor]:
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            yield cursor
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db() -> None:
    with db_cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(150) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(120) NOT NULL,
                description VARCHAR(255) NOT NULL,
                price DECIMAL(10,2) NOT NULL
            )
            """
        )
        cursor.execute("SELECT COUNT(*) AS total FROM products")
        total = int(cursor.fetchone()["total"])
        if total == 0:
            # Query parametrizada para inserir dados controlados sem concatenar SQL.
            cursor.executemany(
                "INSERT INTO products (name, description, price) VALUES (%s, %s, %s)",
                [
                    ("Notebook Corporativo", "Equipamento para produtividade em nuvem.", Decimal("3899.90")),
                    ("Mouse Ergonomico", "Periferico confortavel para operacao diaria.", Decimal("149.90")),
                    ("Monitor 24 Polegadas", "Tela para trabalho com paineis e catalogos.", Decimal("899.90")),
                ],
            )
