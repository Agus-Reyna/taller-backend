```markdown
# Taller API — Pruebas

## Requisitos
- Python 3.10+
- virtualenv (opcional, pero recomendado)

## Preparación del entorno de pruebas

1. Clonar el repositorio (si aún no lo hiciste):

    git clone https://github.com/tu-usuario/taller-api.git
    cd taller-api

2. Crear y activar un entorno virtual:

    python3 -m venv .venv
    source .venv/bin/activate  # Linux / Mac

3. Instalar dependencias necesarias para ejecutar tests:

    .venv/bin/python -m pip install --upgrade pip setuptools
    .venv/bin/pip install -r requirements.txt
    .venv/bin/pip install pytest httpx

## Ejecutar los tests

Desde la raíz del proyecto ejecuta:

```bash
pytest -v
```

Algunas instrucciones útiles:

- Ejecutar un solo archivo de tests:

```bash
pytest tests/test_clients.py -v
```

- Ejecutar un test específico dentro de un archivo:

```bash
pytest tests/test_clients.py::test_create_list_get_update_delete_client -v
```

- Poder ver la cobertura total de los test:

```bash
pytest --cov=app
```

## Notas
- Los tests usan una base de datos SQLite de pruebas (`tests/test.db`), que se crea y elimina automáticamente mediante fixtures.
- Para los tests se stubbean funciones de autenticación y hashing (por ejemplo passwords y tokens), evitando dependencias externas y simplificando la ejecución.
- El entorno de pruebas está pensado para ejecutarse localmente o en CI con solo instalar dependencias y correr `pytest`.

```
