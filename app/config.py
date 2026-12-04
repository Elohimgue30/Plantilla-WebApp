"""Configuración de la aplicación según el entorno."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Valores comunes a todos los entornos."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
    DEBUG = False
    TESTING = False
    TEMPLATES_AUTO_RELOAD = True
    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", "5000"))


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret-key"


class ProductionConfig(Config):
    """Configuración de producción: sin depuración."""


CONFIG_BY_NAME = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Devuelve la clase de configuración indicada o la de APP_ENV."""
    entorno = (name or os.getenv("APP_ENV", "development")).lower()
    return CONFIG_BY_NAME.get(entorno, DevelopmentConfig)
