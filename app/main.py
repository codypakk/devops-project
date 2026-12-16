import os
from urllib.parse import quote_plus

import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


def get_db_url() -> str:
    if db_url := os.getenv("DATABASE_URL"):
        return db_url

    required = ("POSTGRES_USER", "POSTGRES_PASSWORD", "POSTGRES_DB")
    if missing := [v for v in required if not os.getenv(v)]:
        raise RuntimeError(
            "Missing required environment variable(s): "
            f"{', '.join(missing)} (or set DATABASE_URL)"
        )

    user = os.environ["POSTGRES_USER"]
    password = quote_plus(os.environ["POSTGRES_PASSWORD"])
    name = os.environ["POSTGRES_DB"]
    host = os.getenv("POSTGRES_HOST", "db")
    port = os.getenv("POSTGRES_PORT", "5432")

    return f"postgresql://{user}:{password}@{host}:{port}/{name}"


app = FastAPI()

DB_URL = get_db_url()


@app.get("/")
async def root():
    return {"message": "API is running"}


@app.get("/health")
async def health():
    return {"status": "ok"}


class UserCreate(BaseModel):
    name: str
    email: str


@app.post("/users")
async def create_table_and_add_user(user: UserCreate):
    try:
        async with (
            await psycopg.AsyncConnection.connect(DB_URL) as aconn,
            aconn.cursor() as acur,
        ):
            await acur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                )
            """)

            await acur.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
                (user.name, user.email),
            )
            row = await acur.fetchone()
            new_id = row[0]

        return {"id": new_id, "name": user.name, "email": user.email}

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail=f"A user with email '{user.email}' already exists",
        )
    except psycopg.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {e}")


@app.get("/users")
async def list_users():
    try:
        async with (
            await psycopg.AsyncConnection.connect(DB_URL) as aconn,
            aconn.cursor() as acur,
        ):
            await acur.execute("SELECT id, name, email FROM users ORDER BY id")
            rows = await acur.fetchall()

        return [{"id": r[0], "name": r[1], "email": r[2]} for r in rows]

    except psycopg.errors.UndefinedTable:
        return []
    except psycopg.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {e}")
