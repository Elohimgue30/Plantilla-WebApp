"""Fábrica de la aplicación Flask."""

from flask import Flask

from .config import get_config
from .routes import blueprints


def create_app(config_name: str | None = None) -> Flask:
    """Crea y configura la aplicación, registrando los blueprints."""
    app = Flask(__name__)
    app.config.from_object(get_config(config_name))

    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app
