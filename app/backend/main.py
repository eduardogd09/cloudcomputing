from __future__ import annotations

import logging
from decimal import Decimal

from fastapi import FastAPI, HTTPException, Request, status
from pydantic import BaseModel, EmailStr, Field
from pymysql.err import IntegrityError, MySQLError

from db import db_cursor, init_db
from security import LoginRateLimiter, hash_password, verify_password


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("mercantis-api")

app = FastAPI(title="Mercantis API", version="1.0.0")
limiter = LoginRateLimiter()


class RegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr = Field(max_length=150)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr = Field(max_length=150)
    password: str = Field(min_length=1, max_length=128)


class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "mercantis-api"}


@app.post("/api/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest) -> dict[str, str]:
    password_hash = hash_password(payload.password)
    try:
        with db_cursor() as cursor:
            # Query parametrizada: entradas externas nunca sao concatenadas na SQL.
            cursor.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (%s, %s, %s)",
                (payload.name.strip(), payload.email.lower(), password_hash),
            )
    except IntegrityError:
        raise HTTPException(status_code=409, detail="E-mail ja cadastrado")
    except MySQLError:
        logger.exception("Controlled database error during registration")
        raise HTTPException(status_code=500, detail="Nao foi possivel concluir o cadastro")
    return {"message": "Cadastro realizado com sucesso"}


@app.post("/api/login")
def login(payload: LoginRequest, request: Request) -> dict[str, str]:
    client_ip = request.client.host if request.client else "unknown"
    email = payload.email.lower()
    blocked, remaining = limiter.is_blocked(client_ip, email)
    if blocked:
        logger.warning("Blocked login attempt for ip=%s email=%s", client_ip, email)
        raise HTTPException(
            status_code=429,
            detail=f"Bloqueio temporario aplicado. Tente novamente em {remaining}s.",
        )

    try:
        with db_cursor() as cursor:
            # Query parametrizada: o e-mail e tratado como valor, nao como trecho SQL.
            cursor.execute("SELECT password_hash FROM users WHERE email = %s", (email,))
            user = cursor.fetchone()
    except MySQLError:
        logger.exception("Controlled database error during login")
        raise HTTPException(status_code=500, detail="Nao foi possivel processar o login")

    if not user or not verify_password(payload.password, user["password_hash"]):
        locked, _ = limiter.register_failure(client_ip, email)
        logger.warning("Invalid login attempt for ip=%s email=%s", client_ip, email)
        if locked:
            logger.warning("Temporary login lock applied for ip=%s email=%s", client_ip, email)
            raise HTTPException(
                status_code=429,
                detail="Bloqueio temporario aplicado apos multiplas tentativas",
            )
        raise HTTPException(status_code=401, detail="Credenciais invalidas")

    limiter.clear(client_ip, email)
    return {"message": "Login realizado com sucesso"}


def _row_to_product(row: dict) -> Product:
    price = row["price"]
    if isinstance(price, Decimal):
        price = float(price)
    return Product(id=row["id"], name=row["name"], description=row["description"], price=price)


@app.get("/api/products", response_model=list[Product])
def products() -> list[Product]:
    try:
        with db_cursor() as cursor:
            cursor.execute("SELECT id, name, description, price FROM products ORDER BY id")
            rows = cursor.fetchall()
    except MySQLError:
        logger.exception("Controlled database error while listing products")
        raise HTTPException(status_code=500, detail="Nao foi possivel carregar produtos")
    return [_row_to_product(row) for row in rows]


@app.get("/api/products/search", response_model=list[Product])
def search_products(q: str = "") -> list[Product]:
    term = q.strip()[:80]
    try:
        with db_cursor() as cursor:
            # LIKE parametrizado: payloads de SQL Injection sao tratados como texto comum.
            cursor.execute(
                """
                SELECT id, name, description, price
                FROM products
                WHERE name LIKE %s OR description LIKE %s
                ORDER BY id
                """,
                (f"%{term}%", f"%{term}%"),
            )
            rows = cursor.fetchall()
    except MySQLError:
        logger.exception("Controlled database error while searching products")
        raise HTTPException(status_code=500, detail="Nao foi possivel buscar produtos")
    return [_row_to_product(row) for row in rows]
