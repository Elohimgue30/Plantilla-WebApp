# Recetario de comandos

Comandos para trabajar con la plantilla desde la raíz de `plantilla-Base/`.

## Entorno virtual

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

Linux / macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip install -e ".[dev]"
```

## Ejecutar la aplicación

```powershell
.\.venv\Scripts\python.exe run.py
```

```bash
.venv/bin/python run.py
```

También se puede usar el CLI de Flask:

```powershell
$env:FLASK_APP = "run:app"
.\.venv\Scripts\python.exe -m flask run
```

```bash
FLASK_APP=run:app .venv/bin/python -m flask run
```

La aplicación queda disponible en `http://127.0.0.1:5000/`.

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest
```

```bash
.venv/bin/python -m pytest
```

Con detalle y cobertura de la ruta principal:

```bash
python -m pytest -v tests/test_home.py
```

## Calidad de código

```bash
python -m ruff check app tests run.py
python -m ruff format --check app tests run.py
```

## Instalación del paquete

```bash
python -m pip install -e .
python -m pip install -e ".[dev]"
```

## Variables de entorno

```powershell
Copy-Item .env.example .env
```

```bash
cp .env.example .env
```

Editar `.env` con los valores del entorno. Nunca versionar ese archivo.
