"""Pruebas de humo de la ruta principal."""


def test_index_responde_ok(client):
    response = client.get("/")
    assert response.status_code == 200


def test_index_muestra_el_titulo(client):
    response = client.get("/")
    assert b"Plantilla WebApp" in response.data


def test_index_carga_recursos_estaticos(client):
    for recurso in (
        "/static/css/style.css",
        "/static/js/main.js",
        "/static/images/favicon.svg",
    ):
        assert client.get(recurso).status_code == 200


def test_ruta_inexistente_devuelve_404(client):
    assert client.get("/no-existe").status_code == 404


def test_la_configuracion_de_pruebas_esta_activa(app):
    assert app.config["TESTING"] is True
    assert app.config["DEBUG"] is False
