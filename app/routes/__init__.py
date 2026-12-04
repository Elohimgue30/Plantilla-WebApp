"""Registro de blueprints de la aplicación."""

from .home import bp as home_bp

blueprints = (home_bp,)

__all__ = ["blueprints", "home_bp"]
