# fastapi-shopapi-mp — API de expedientes policiales

Proyecto FastAPI con Clean Architecture (domain → application → infrastructure/presentation).
Autor: **Hernán Varas**.

## Ejecutar

```bash
echo "SECRET_KEY=clave-secreta-de-prueba" > .env
uv sync
uv run uvicorn app.main_mp:app --reload
```

## Pruebas

```bash
uv run pytest
```
