"""Fixtures compartidas por la suite de pruebas."""

import pytest

from app import create_app


@pytest.fixture()
def app():
    """Aplica la configuración de pruebas sin servicio externo."""
    application = create_app("testing")
    yield application


@pytest.fixture()
def client(app):
    """Cliente HTTP para probar las rutas sin levantar el servidor."""
    return app.test_client()
