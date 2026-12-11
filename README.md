

# Proyecto — Plantillas Python y WebApp

Workspace con dos proyectos de referencia listos para copiar y adaptar:

- **`Plantilla WebApp`**: aplicación web con Flask, fábrica de aplicación, blueprints, plantillas Jinja2, estáticos y pruebas con `pytest`.
- **`plantilla-Base`**: proyecto Python de consola, sin dependencias externas, con lógica separada y pruebas con `unittest`.

Este README es la entrada principal del workspace y conserva el **formato técnico estándar de 12 secciones** definido en [`ESTANDAR_DOCUMENTACION.md`](ESTANDAR_DOCUMENTACION.md).

## Índice

- [Proyecto — Plantillas Python y WebApp](#proyecto--plantillas-python-y-webapp)
  - [Índice](#índice)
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
  - [Documentación relacionada](#documentación-relacionada)

---

## 1. Identificación del documento y datos del proyecto

| Dato | Valor | Evidencia |
|---|---|---|
| ID del documento | `DOC-TEC-WS-001` | Convención de `ESTANDAR_DOCUMENTACION.md` |
| Título | Proyecto — Plantillas Python y WebApp | Este documento |
| Workspace | `Proyecto` | Ruta `C:\Users\Estudiante\Documents\Nueva carpeta\Proyecto` |
| Proyectos | `Plantilla WebApp`, `plantilla-Base` | Carpetas del workspace |
| Propósito | Reunir plantillas reproducibles para proyectos web y de consola | `README.md` de cada proyecto |
| Rama y commit — WebApp | `main` · `ea65842` | `git status --short --branch`, `git rev-parse --short HEAD` |
| Rama y commit — Base | `main` · `2351541` | `git status --short --branch`, `git rev-parse --short HEAD` |
| Control de versiones del workspace | No aplica: la raíz no es un repositorio Git | `git status` en la raíz no reconoce repositorio |
| Responsable | No declarado en los repositorios | No existe `CODEOWNERS`; autor de commits: `Elohimgue30` |
| Fecha de emisión | 2026-12-01 | `Get-Date -Format 'yyyy-MM-dd HH:mm zzz'` → `2026-12-01 20:28 -05:00` |
| Fuentes de evidencia | READMEs, `docs/`, `git log`, `pytest`, `unittest`, `pip list`, `flask routes` | Comandos registrados en las secciones 5-9 |

## 2. Resumen ejecutivo

El workspace contiene dos plantillas independientes y verificadas:

| Proyecto | Qué resuelve | Estado | Última validación |
|---|---|---|---|
| `Plantilla WebApp` | Base para aplicaciones Flask con ruta `/`, plantillas y estáticos | Plantilla estable | `pytest` → **5 passed in 0.45s** (2026-12-01) |
| `plantilla-Base` | Base para programas de consola en Python sin dependencias externas | Plantilla estable | `unittest` → **7 tests OK** (2026-12-01) |

Ambas incluyen documentación técnica con las 12 secciones, README con índice y evidencias de ejecución. La raíz del workspace no tiene despliegue ni automatización CI; cada proyecto se ejecuta y prueba por separado.

## 3. Función principal, alcance y exclusiones

**Función principal de `Plantilla WebApp`:** `create_app()` (`Plantilla WebApp/app/__init__.py:9-17`) construye la aplicación Flask, carga la configuración y registra el blueprint `home`; `index()` (`Plantilla WebApp/app/routes/home.py:8-11`) responde `GET /` con HTML.

**Función principal de `plantilla-Base`:** `main()` (`plantilla-Base/main.py:13-20`) solicita tres notas, calcula el promedio y devuelve `Promocionado`, `regular` o `Reprobado`.

**Alcance incluido:**

- WebApp: fábrica de aplicación, configuración por entorno, blueprint principal, plantillas `base.html`/`index.html`, CSS, JS, favicon y pruebas de humo.
- Base: entrada de consola, validación de notas, reglas de evaluación puras y pruebas unitarias.
- Documentación: estándar de 12 secciones, índice general y recetarios de comandos.

**Exclusiones:**

- WebApp: no tiene base de datos, autenticación, formularios, API JSON ni despliegue a producción.
- Base: no tiene interfaz web, persistencia ni dependencias externas.
- Workspace: no tiene repositorio Git raíz, CI compartido ni scripts de despliegue.

## 4. Arquitectura con diagrama Mermaid y flujo principal

```mermaid
flowchart TD
    U[Desarrollador] --> W[Plantilla WebApp]
    U --> B[plantilla-Base]

    W --> WF[create_app<br/>app/__init__.py]
    WF --> WR[Blueprint home<br/>app/routes/home.py]
    WR --> WT[Plantillas Jinja2<br/>y estáticos]
    W --> WP[pytest: 5 pruebas]

    B --> BM[main.py]
    BM --> BR[src/notas.py<br/>reglas puras]
    BM --> BC[src/consola.py<br/>entrada validada]
    B --> BT[unittest: 7 pruebas]

    W --> WD[docs/DOCUMENTACION_TECNICA.md]
    B --> BD[docs/DOCUMENTACION_TECNICA.md]
    WD --> I[README raíz / INDICE.md]
    BD --> I
```

**Componentes:**

| Componente | Responsabilidad | Evidencia |
|---|---|---|
| `Plantilla WebApp/app/__init__.py` | Fábrica y registro de blueprints | `create_app()` en `app/__init__.py:9-17` |
| `Plantilla WebApp/app/config.py` | Configuración por entorno y `.env` | `app/config.py:6-44` |
| `Plantilla WebApp/app/routes/home.py` | Ruta `/` | `app/routes/home.py:8-11` |
| `Plantilla WebApp/app/templates/` | Presentación Jinja2 | `base.html`, `index.html` |
| `plantilla-Base/main.py` | Entrada y composición del flujo de consola | `main.py:13-24` |
| `plantilla-Base/src/consola.py` | Lectura validada y pantalla | `src/consola.py:6-30` |
| `plantilla-Base/src/notas.py` | Reglas de promedio y clasificación | `src/notas.py:1-27` |

**Flujo principal:**

1. El desarrollador elige la plantilla según el tipo de proyecto.
2. En WebApp, `create_app()` carga la configuración y registra `home`; una petición `GET /` renderiza `index.html`.
3. En Base, `main()` lee tres notas, delega el cálculo en `src/notas.py` y muestra el resultado.
4. Cada proyecto se valida con su suite (`pytest` o `unittest`) y se documenta en `docs/DOCUMENTACION_TECNICA.md`.

**Decisiones:**

| Decisión | Regla | Evidencia |
|---|---|---|
| Separar web y consola | Dos carpetas independientes con dependencias propias | `Plantilla WebApp/requirements.txt`, `plantilla-Base/requirements.txt` |
| WebApp sin base de datos | Mantener la plantilla mínima | Sin ORM ni migraciones en `git ls-files` |
| Base sin dependencias | Usar solo biblioteca estándar | `plantilla-Base/requirements.txt` solo contiene comentarios |
| Documentación obligatoria | 12 secciones en orden | `ESTANDAR_DOCUMENTACION.md` |

## 5. Estructura real del repositorio

```text
Proyecto/
├── README.md                        # este documento (entrada principal)
├── INDICE.md                        # índice general del workspace
├── ESTANDAR_DOCUMENTACION.md        # estándar de las 12 secciones
├── Plantilla WebApp/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── home.py
│   │   ├── templates/
│   │   │   ├── base.html
│   │   │   └── index.html
│   │   └── static/
│   │       ├── css/style.css
│   │       ├── js/main.js
│   │       └── images/favicon.svg
│   ├── tests/
│   │   ├── conftest.py
│   │   └── test_home.py
│   ├── docs/
│   │   ├── DOCUMENTACION_TECNICA.md
│   │   ├── ESTANDAR_DOCUMENTACION.md
│   │   ├── comandos.md
│   │   └── examples/
│   │       ├── README.md
│   │       └── ejercicios.md
│   ├── .env.example
│   ├── .gitignore
│   ├── pyproject.toml
│   ├── requirements.txt
│   ├── run.py
│   └── README.md
└── plantilla-Base/
    ├── src/
    │   ├── __init__.py
    │   ├── consola.py
    │   └── notas.py
    ├── tests/
    │   ├── __init__.py
    │   └── test_notas.py
    ├── docs/
    │   ├── DOCUMENTACION_TECNICA.md
    │   ├── ESTANDAR_DOCUMENTACION.md
    │   └── ejercicios.md
    ├── .env.example
    ├── .gitattributes
    ├── .gitignore
    ├── Introduccion.py
    ├── main.py
    ├── requirements.txt
    └── README.md
```

**Carpetas clave:**

- `Plantilla WebApp/`: plantilla Flask completa y ejecutable.
- `plantilla-Base/`: plantilla de consola sin dependencias.
- `docs/` de cada proyecto: documentación técnica, estándar local y material de referencia.

**Generado/ignorado:** cada proyecto ignora su `.venv/`, `__pycache__/`, `.pytest_cache/` y `.env`. La estructura detallada y verificada con `git ls-files` está en la sección 5 de cada documentación técnica.

**Advertencia:** las carpetas vacías no se versionan; las imágenes de WebApp se mantienen con `favicon.svg`.

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

| Elemento | Versión observada | Proyecto | Función | Evidencia |
|---|---|---|---|---|
| Python | 3.11.1 | Ambos | Lenguaje y runtime | `python --version` |
| Flask | 3.1.3 | WebApp | Framework web, rutas y plantillas | `pip list` |
| Werkzeug | 3.1.9 | WebApp | Servidor WSGI de desarrollo | `pip list` |
| Jinja2 | 3.1.6 | WebApp | Motor de plantillas | `pip list` |
| python-dotenv | 1.2.4 | WebApp | Carga de `.env` | `pip list` |
| pytest | 8.4.2 | WebApp | Pruebas automatizadas | `pip list` |
| `unittest` | Biblioteca estándar | Base | Pruebas unitarias | `tests/test_notas.py` |
| Git | 2.56.0 | Ambos | Control de versiones local | `git --version` |

Las dependencias declaradas están en `Plantilla WebApp/requirements.txt` y `Plantilla WebApp/pyproject.toml`; `plantilla-Base` solo usa la biblioteca estándar.

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

- **Bases de datos:** No aplica en ninguno de los dos proyectos. No hay ORM, migraciones ni cadenas de conexión.
- **Integraciones:** No aplica. No hay llamadas a APIs externas, colas ni servicios de terceros.
- **Configuración por entorno de WebApp:** `APP_ENV`, `SECRET_KEY`, `FLASK_RUN_HOST` y `FLASK_RUN_PORT` (`Plantilla WebApp/app/config.py`, `.env.example`).
- **Configuración por entorno de Base:** No aplica; el comportamiento se controla con constantes y argumentos de funciones.
- **Gestión de secretos:** cada proyecto versiona solo `.env.example`; `.env` está en `.gitignore` y no aparece en `git ls-files`.
- **Evidencia de ausencia de credenciales:** los valores publicados son marcadores de ejemplo (`change-me-in-production`, `dev-only-change-me`), no secretos reales.

## 8. Instalación, ejecución, pruebas y despliegue

**Requisitos previos:** Python 3.11 o superior y Git opcional para el control de versiones.

**`Plantilla WebApp` — Windows/PowerShell:**

```powershell
cd "Plantilla WebApp"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
Copy-Item .env.example .env
.\.venv\Scripts\python.exe run.py
```

Abrir <http://127.0.0.1:5000/>. Pruebas:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Resultado observado: `5 passed in 0.45s` (2026-12-01).

**`plantilla-Base` — Windows/PowerShell:**

```powershell
cd "plantilla-Base"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Pruebas:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
```

Resultado observado: `Ran 7 tests in 0.007s — OK` (2026-12-01).

En Linux/macOS, sustituir la ruta del intérprete por `.venv/bin/python` y `Copy-Item` por `cp`.

**Despliegue:** No implementado en ninguno de los dos proyectos. No hay `Dockerfile`, workflows CI ni servidor WSGI de producción. WebApp requeriría un servidor WSGI (Gunicorn/Waitress), `APP_ENV=production` y una `SECRET_KEY` real.

## 9. API/endpoints y comportamiento funcional relevante

**`Plantilla WebApp` — endpoints HTTP:**

| Método | Ruta | Entrada | Salida | Estado | Evidencia |
|---|---|---|---|---|---|
| GET | `/` | Ninguna | HTML de inicio | 200 | `app/routes/home.py:8-11` |
| GET | `/static/css/style.css` | Ninguna | CSS | 200 | `tests/test_home.py:20-22` |
| GET | `/static/js/main.js` | Ninguna | JavaScript | 200 | `app/templates/base.html:27` |
| GET | `/static/images/favicon.svg` | Ninguna | SVG | 200 | `app/templates/base.html:7` |
| GET | `/no-existe` | Ninguna | Página 404 | 404 | `tests/test_home.py:25-26` |

**`plantilla-Base` — comportamiento de consola:**

| Entrada | Salida | Evidencia |
|---|---|---|
| Tres notas `7, 7, 7` | `Promocionado: 7.0` | `src/notas.py:17-18` |
| Tres notas `5, 5, 5` | `regular: 5.0` | `src/notas.py:19-20` |
| Tres notas `3.99, 3.99, 3.99` | `Reprobado` | `src/notas.py:21` |
| Texto no numérico | Mensaje de error y reintento | `src/consola.py:18-20` |
| Nota fuera de 0-10 | Mensaje de error y reintento | `src/consola.py:27-29` |

Los detalles completos de cada proyecto están en su `docs/DOCUMENTACION_TECNICA.md`, sección 9.

## 10. Operación, seguridad, privacidad, respaldo y recuperación

- **Operación:** WebApp se ejecuta con `python run.py` (servidor de desarrollo en `127.0.0.1:5000`); Base se ejecuta con `python main.py` y termina al completar el flujo.
- **Seguridad:** WebApp debe cambiar `SECRET_KEY` en producción y no exponer el servidor de desarrollo; no hay autenticación ni formularios. Base no tiene superficie remota.
- **Privacidad:** ninguno de los dos proyectos persiste datos personales. Las notas de Base y las peticiones de WebApp solo viven en memoria durante la ejecución.
- **Respaldo:** cada proyecto está versionado en su propio repositorio Git local (`main`). La raíz del workspace no es un repositorio; los dos proyectos no tienen remoto configurado.
- **Recuperación:** copiar la carpeta, crear el `.venv`, instalar dependencias y ejecutar la suite correspondiente. No se requieren datos externos.
- **Riesgos:** (1) sin remoto, el respaldo es solo local; mitigación: configurar un remoto. (2) WebApp usa el servidor de desarrollo; mitigación: servidor WSGI en producción. (3) Claves por defecto en WebApp; mitigación: inyectar `SECRET_KEY` real.

## 11. Soporte técnico y procedimiento de reporte

- **Canal:** No definido. Ningún proyecto tiene remote (`git remote -v` sin salida); reportar al dueño local del repositorio.
- **Datos obligatorios:** proyecto, commit (`ea65842` en WebApp, `2351541` en Base), `APP_ENV` si aplica, sistema operativo, versión de Python, comando ejecutado, entrada, resultado esperado, resultado real y traceback.
- **Severidad:** crítico (no arranca o 500 en `/`), alto (resultado incorrecto), medio (plantilla/estático roto), bajo (detalle visual).
- **Tiempo de respuesta objetivo:** No definido.
- **Escalado:** No definido en los repositorios; responsable declarado: No declarado.

## 12. Versión, fecha de actualización e historial de cambios

| Versión | Fecha | Commit | Cambio |
|---|---|---|---|
| 1.0 | 2026-12-01 | No aplica (workspace sin Git raíz) | README raíz con índice de las 12 secciones, resumen de ambos proyectos y enlaces a su documentación |

**Historial de los proyectos:**

| Proyecto | Commit actual | Último cambio |
|---|---|---|
| `Plantilla WebApp` | `ea65842` | README con índices y evidencia técnica actualizada |
| `plantilla-Base` | `2351541` | Documentación técnica e índice en README |

**Última actualización:** 2026-12-01 (entorno: `2026-12-01 20:28 -05:00`).

---

## Documentación relacionada

- [Índice general del workspace](INDICE.md)
- [Estándar de documentación](ESTANDAR_DOCUMENTACION.md)
- [README de Plantilla WebApp](Plantilla%20WebApp/README.md)
- [Documentación técnica de Plantilla WebApp](Plantilla%20WebApp/docs/DOCUMENTACION_TECNICA.md)
- [README de plantilla-Base](plantilla-Base/README.md)
- [Documentación técnica de plantilla-Base](plantilla-Base/docs/DOCUMENTACION_TECNICA.md)
