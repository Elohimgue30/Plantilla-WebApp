"""Rutas públicas de inicio."""

from flask import Blueprint, render_template

bp = Blueprint("home", __name__)


@bp.route("/")
def index() -> str:
    """Renderiza la página de inicio."""
    return render_template("index.html", title="Plantilla WebApp")
