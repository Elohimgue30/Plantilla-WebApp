# plantilla-Base

Plantilla mínima y reproducible para aplicaciones web con **Flask**. Incluye fábrica de aplicación, blueprints, configuración por entorno, plantillas Jinja2, archivos estáticos y pruebas de humo.

## Índice

- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Ejecución](#ejecución)
- [Pruebas](#pruebas)
- [Estructura](#estructura)
- [Configuración](#configuración)
- [Rutas](#rutas)
- [Convenciones](#convenciones)
- [Uso como plantilla](#uso-como-plantilla)
- [Documentación adicional](#documentación-adicional)

## Requisitos

- Python 3.11 o superior.

Dependencias de ejecución: `Flask` y `python-dotenv`. El entorno de desarrollo añade `pytest` y `ruff`.

## Instalación

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

Linux / macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip install -e ".[dev]"
cp .env.example .env
```

## Ejecución

```powershell
.\.venv\Scripts\python.exe run.py
```

```bash
.venv/bin/python run.py
```

Abrir `http://127.0.0.1:5000/`. El host y el puerto se pueden cambiar en `.env` (`HOST`, `PORT`).

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest
```

```bash
.venv/bin/python -m pytest
```

La suite verifica que la ruta principal responde, que muestra el título, que los recursos estáticos están disponibles y que una ruta inexistente devuelve 404.

## Estructura

```text
Plantilla Base/
├── app/
│ ├── __init__.py # create_app(): fabrica de aplicacion y registro de blueprints
│ ├── config.py # configuracion por entorno desde variables de entorno
│ ├── routes/
│ │ ├── __init__.py # exporta el blueprint principal
│ │ └── home.py # ruta de inicio
│ ├── templates/
│ │ ├── base.html # plantilla base con bloques Jinja2
│ │ └── index.html # pagina de inicio
│ └── static/
│ ├── css/
│ │ └── style.css # estilos base
│ ├── js/
│ │ └── main.js # punto de entrada de JavaScript
│ └── images/ # imagenes del sitio
├── tests/
│ ├── conftest.py # fixtures compartidas (cliente de pruebas)
│ └── test_home.py # pruebas de humo de la ruta principal
├── docs/
│ ├── comandos.md # recetario de comandos
│ └── examples/ # ejercicios de consola conservados como referencia
├── .env.example # variables de ejemplo, sin secretos reales
├── .gitignore # exclusiones de secretos, bytecode, entornos y cache
├── pyproject.toml # dependencias, extras de desarrollo y herramientas
├── requirements.txt # dependencias de ejecucion
├── run.py # entrada para ejecucion local
└── README.md # documentacion tecnica del proyecto
```

`.git/` y `.venv/` son herramientas locales y no forman parte del código versionado.

## Configuración

`app/config.py` define tres entornos seleccionables con `APP_ENV` o con `create_app(nombre)`:

| Entorno | Clase | Características |
|---|---|---|
| `development` (por defecto) | `DevelopmentConfig` | `DEBUG=True`, recarga de plantillas |
| `testing` | `TestingConfig` | `TESTING=True`, clave de prueba, sin depuración |
| `production` | `ProductionConfig` | Sin depuración; requiere `SECRET_KEY` real |

Variables de entorno leídas desde `.env`: `APP_ENV`, `SECRET_KEY`, `HOST` y `PORT`. Solo se versiona `.env.example`.

## Rutas

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Página de inicio (`home.index`), plantilla `index.html` |
| `GET` | `/static/<ruta>` | CSS, JavaScript e imágenes servidos por Flask |

El blueprint `home` se registra en `app/routes/__init__.py` y se exporta desde `create_app()` en `app/__init__.py`.

## Convenciones

- `app/routes/` contiene blueprints; cada blueprint define sus rutas con `render_template`.
- `app/templates/base.html` define los bloques `title`, `styles`, `content` y `scripts`; las demás plantillas la extienden.
- `app/static/` agrupa CSS, JavaScript e imágenes; se referencia con `url_for('static', ...)`.
- La configuración se lee desde variables de entorno; los secretos nunca se versionan.
- Mensajes y documentación en español; nombres de variables en inglés.
- Toda ruta nueva debe acompañarse de una prueba en `tests/`.

## Uso como plantilla

1. Copiar la carpeta al proyecto nuevo.
2. Crear `.env` a partir de `.env.example` y ajustar los valores.
3. Renombrar el paquete `app`, el proyecto en `pyproject.toml` y el título de `app/templates/base.html`.
4. Añadir blueprints en `app/routes/` y registrarlo en `app/routes/__init__.py`.
5. Añadir pruebas en `tests/` y ejecutar `pytest`.
6. Actualizar este README antes del primer commit.

## Documentación adicional

- [Recetario de comandos](docs/comandos.md).
- [Ejercicios de consola conservados como referencia](docs/examples/README.md).
