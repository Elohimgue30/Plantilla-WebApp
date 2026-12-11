# plantilla-Base — Plantilla WebApp con Flask

Plantilla mínima y reproducible para aplicaciones web con **Flask**: fábrica de aplicación, blueprints, configuración por entorno, plantillas Jinja2, archivos estáticos y pruebas con `pytest`.

Repositorio: https://github.com/Elohimgue30/Plantilla-WebApp · rama `main`.

Este README conserva el **formato técnico estándar de 12 secciones**.

## Índice

- [1. Identificación del documento y datos del proyecto](#1-identificación-del-documento-y-datos-del-proyecto)
- [2. Resumen ejecutivo](#2-resumen-ejecutivo)
- [3. Función principal, alcance y exclusiones](#3-función-principal-alcance-y-exclusiones)
- [4. Arquitectura con diagrama Mermaid y flujo principal](#4-arquitectura-con-diagrama-mermaid-y-flujo-principal)
- [5. Estructura real del repositorio](#5-estructura-real-del-repositorio)
- [6. Tecnologías, lenguajes, frameworks y dependencias con su función](#6-tecnologías-lenguajes-frameworks-y-dependencias-con-su-función)
- [7. Bases de datos, integraciones y configuración por entorno, sin credenciales](#7-bases-de-datos-integraciones-y-configuración-por-entorno-sin-credenciales)
- [8. Instalación, ejecución, pruebas y despliegue](#8-instalación-ejecución-pruebas-y-despliegue)
- [9. API/endpoints y comportamiento funcional relevante](#9-apiendpoints-y-comportamiento-funcional-relevante)
- [10. Operación, seguridad, privacidad, respaldo y recuperación](#10-operación-seguridad-privacidad-respaldo-y-recuperación)
- [11. Soporte técnico y procedimiento de reporte](#11-soporte-técnico-y-procedimiento-de-reporte)
- [12. Versión, fecha de actualización e historial de cambios](#12-versión-fecha-de-actualización-e-historial-de-cambios)

---

## 1. Identificación del documento y datos del proyecto

| Dato | Valor | Evidencia |
|---|---|---|
| ID del documento | `DOC-TEC-PB-001` | Formato estándar de 12 secciones |
| Título | plantilla-Base — Plantilla WebApp con Flask | Este documento |
| Repositorio | `Elohimgue30/Plantilla-WebApp` | `git remote -v` |
| Rama y commit | `main` · ver `git rev-parse --short HEAD` | `git status --short --branch` |
| Propósito | Base reproducible para aplicaciones Flask pequeñas | `pyproject.toml` |
| Responsable | `Elohimgue30` | Autor de los commits del repositorio |
| Fecha de emisión | 2026-12-10 | Fecha de actualización de este README |
| Fuentes de evidencia | `git ls-files`, `git log`, `pytest`, `pip list` | Secciones 5-9 |

## 2. Resumen ejecutivo

El repositorio contiene una única plantilla Flask lista para copiar y adaptar.

| Proyecto | Qué resuelve | Estado | Última validación |
|---|---|---|---|
| `plantilla-Base` | Aplicación Flask mínima con ruta `/`, plantillas y estáticos | Plantilla estable | `pytest` → **5 passed** (2026-12-10) |

Incluye documentación de uso, recetario de comandos y pruebas de humo. No tiene base de datos, autenticación, formularios, API JSON ni despliegue a producción.

## 3. Función principal, alcance y exclusiones

**Función principal:** `create_app()` (`app/__init__.py:9-17`) construye la aplicación Flask, carga la configuración y registra los blueprints; `index()` (`app/routes/home.py:8-11`) responde `GET /` con HTML.

**Alcance incluido:**

- Fábrica de aplicación y configuración por entorno (`APP_ENV`, `SECRET_KEY`, `HOST`, `PORT`).
- Blueprint principal, plantillas Jinja2 (`base.html`, `index.html`), CSS, JS y favicon SVG.
- Pruebas de humo de la ruta, de los recursos estáticos y de la configuración de pruebas.

**Exclusiones:** sin base de datos, ORM, migraciones, autenticación, formularios, API JSON, colas ni servidor WSGI de producción.

## 4. Arquitectura con diagrama Mermaid y flujo principal

```mermaid
flowchart TD
    U[Desarrollador] --> R[run.py]
    R --> F[create_app<br/>app/__init__.py]
    F --> C[get_config<br/>app/config.py]
    F --> B[Blueprint home<br/>app/routes/home.py]
    B --> T[Plantillas Jinja2<br/>y estáticos]
    T --> H[Respuesta HTTP /]
    F --> P[pytest: 5 pruebas]
```

**Componentes:**

| Componente | Responsabilidad | Evidencia |
|---|---|---|
| `run.py` | Punto de entrada local | `create_app().run(...)` |
| `app/__init__.py` | Fábrica y registro de blueprints | `create_app()` |
| `app/config.py` | Configuración por entorno y `.env` | `get_config()` |
| `app/routes/home.py` | Ruta `/` | `@bp.route("/")` |
| `app/templates/` | Presentación Jinja2 | `base.html`, `index.html` |
| `app/static/` | CSS, JavaScript e imagen | `style.css`, `main.js`, `favicon.svg` |
| `tests/` | Pruebas de humo y fixtures | `conftest.py`, `test_home.py` |

**Flujo principal:**

1. `run.py` invoca `create_app()`, que selecciona la configuración y registra los blueprints.
2. Una petición `GET /` ejecuta `home.index()` y renderiza `index.html` sobre `base.html`.
3. Los recursos estáticos se sirven desde `app/static/` mediante `url_for('static', ...)`.
4. `pytest` valida la ruta, el título, los estáticos, el 404 y la configuración de pruebas.

**Decisiones:**

| Decisión | Regla | Evidencia |
|---|---|---|
| Fábrica de aplicación | Permite crear instancias con distinta configuración | `create_app(config_name)` |
| Sin base de datos | Mantener la plantilla mínima | Sin ORM ni migraciones en `git ls-files` |
| Secretos fuera del código | Solo se versiona `.env.example` | `.env` en `.gitignore` |
| Documentación en español | Comentarios y README en español | Este documento |

## 5. Estructura real del repositorio

```text
plantilla-Base/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes/
│   │   ├── __init__.py
│   │   └── home.py
│   ├── templates/
│   │   ├── base.html
│   │   └── index.html
│   └── static/
│       ├── css/style.css
│       ├── js/main.js
│       └── images/favicon.svg
├── tests/
│   ├── conftest.py
│   └── test_home.py
├── docs/
│   ├── comandos.md
│   └── examples/
│       ├── README.md
│       └── ejercicios_consola.md
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── run.py
└── README.md
```

**Generado/ignorado:** `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `plantilla_base.egg-info/` y `.env` no se versionan. La lista autorizada se verifica con `git ls-files`.

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

| Elemento | Versión observada | Función | Evidencia |
|---|---|---|---|
| Python | 3.11 | Lenguaje y runtime | `requires-python = ">=3.11"` |
| Flask | 3.x | Framework web, rutas y plantillas | `requirements.txt` |
| Werkzeug | 3.x | Servidor WSGI de desarrollo | Dependencia de Flask |
| Jinja2 | 3.x | Motor de plantillas | Dependencia de Flask |
| python-dotenv | 1.x | Carga de `.env` | `requirements.txt` |
| pytest | 8.x | Pruebas automatizadas | `[project.optional-dependencies] dev` |
| ruff | 0.6+ | Linting | `[project.optional-dependencies] dev` |
| Git | 2.56 | Control de versiones | `git --version` |

Las dependencias se declaran en `requirements.txt` y `pyproject.toml`.

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

- **Bases de datos e integraciones:** no aplica; no hay ORM, migraciones, APIs externas ni colas.
- **Variables de entorno:** `APP_ENV`, `SECRET_KEY`, `HOST` y `PORT` (`app/config.py`).
- **Entornos:** `development` (por defecto, `DEBUG=True`), `testing` (`TESTING=True`) y `production` (sin depuración; requiere `SECRET_KEY` real).
- **Gestión de secretos:** solo se versiona `.env.example`; `.env` está en `.gitignore`. Los valores publicados (`dev-only-change-me`, `test-secret-key`) son marcadores, no secretos reales.

## 8. Instalación, ejecución, pruebas y despliegue

**Requisitos previos:** Python 3.11 o superior y Git.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
Copy-Item .env.example .env
.\.venv\Scripts\python.exe run.py
```

**Linux / macOS:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip install -e ".[dev]"
cp .env.example .env
.venv/bin/python run.py
```

Abrir <http://127.0.0.1:5000/>. Pruebas:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

```bash
.venv/bin/python -m pytest
```

Resultado observado: **5 passed** (2026-12-10).

**Despliegue:** no implementado. Para producción se requiere un servidor WSGI (Gunicorn/Waitress), `APP_ENV=production` y una `SECRET_KEY` real.

## 9. API/endpoints y comportamiento funcional relevante

| Método | Ruta | Entrada | Salida | Estado | Evidencia |
|---|---|---|---|---|---|
| GET | `/` | Ninguna | HTML de inicio con el título | 200 | `tests/test_home.py` |
| GET | `/static/css/style.css` | Ninguna | CSS | 200 | `tests/test_home.py` |
| GET | `/static/js/main.js` | Ninguna | JavaScript | 200 | `tests/test_home.py` |
| GET | `/static/images/favicon.svg` | Ninguna | SVG | 200 | `tests/test_home.py` |
| GET | `/no-existe` | Ninguna | Página 404 | 404 | `tests/test_home.py` |

La configuración de pruebas activa `TESTING=True` y `DEBUG=False` (`app/config.py:27-29`).

## 10. Operación, seguridad, privacidad, respaldo y recuperación

- **Operación:** `python run.py` inicia el servidor de desarrollo en `127.0.0.1:5000`.
- **Seguridad:** cambiar `SECRET_KEY` en producción y no exponer el servidor de desarrollo; no hay autenticación ni formularios.
- **Privacidad:** no se persisten datos personales; las peticiones solo viven en memoria durante la ejecución.
- **Respaldo:** repositorio Git con remoto `origin` en `https://github.com/Elohimgue30/Plantilla-WebApp.git`, rama `main`.
- **Recuperación:** clonar, crear `.venv`, instalar dependencias, copiar `.env.example` a `.env` y ejecutar `pytest`.
- **Riesgos:** servidor de desarrollo en producción y claves por defecto; mitigación: servidor WSGI y `SECRET_KEY` real.

## 11. Soporte técnico y procedimiento de reporte

- **Canal:** Issues del repositorio `Elohimgue30/Plantilla-WebApp`.
- **Datos obligatorios:** commit (`git rev-parse --short HEAD`), `APP_ENV`, sistema operativo, versión de Python, comando ejecutado, resultado esperado, resultado real y traceback.
- **Severidad:** crítico (no arranca o 500 en `/`), alto (resultado incorrecto), medio (plantilla/estático roto), bajo (detalle visual).
- **Tiempo de respuesta objetivo:** no definido.
- **Escalado:** no definido; responsable declarado: `Elohimgue30`.

## 12. Versión, fecha de actualización e historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-03 | Estructura Flask, pruebas y `.gitignore` inicial (commit `ff6fad0`) |
| 1.1 | 2026-12-10 | README adaptado al contenido real del repositorio, sin rutas locales ni datos obsoletos |

**Última actualización:** 2026-12-10.

---

## Documentación relacionada

- [Recetario de comandos](docs/comandos.md)
- [Ejercicios de consola conservados como referencia](docs/examples/README.md)
- [Variables de entorno de ejemplo](.env.example)
- [Dependencias y herramientas](pyproject.toml)
