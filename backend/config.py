import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import URL
from datetime import timedelta

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def _required_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Falta configurar {name} en el archivo .env")
    return value


class Config:
    SQLALCHEMY_DATABASE_URI = URL.create(
        "mysql+pymysql",
        username=_required_env("DB_USER"),
        password=os.getenv("DB_PASSWORD", ""),
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=_required_env("DB_NAME"),
        query={"charset": "utf8mb4"},
    )
    JWT_SECRET_KEY = _required_env("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=8)