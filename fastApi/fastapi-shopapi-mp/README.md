# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 05 — Modelos ORM, mappers y repositorios concretos

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-05 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-05-MODELOS-SQLALCHEMY` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **20 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se declaran los **modelos ORM** en `app/infrastructure/db/models_mp/` (un archivo por tabla): `detectives`, `delitos`, `evidencias`, `expedientes`, `items_expediente`, `password_reset_tokens` y `blacklisted_tokens`.
2. Se redactan los **mappers ORM → entidad** (`persistence/mappers_mp.py`).
3. Se implementan los **seis repositorios concretos** (`Sqlalchemy*Repository`), únicos lugares que escriben SQL.
4. Se refuerza `tests/conftest.py`: base SQLite en memoria, recreada desde cero en cada prueba, con `dependency_overrides`.
5. Se agrega `tests/test_repositories_mp.py`.

Las diligencias de las ramas anteriores (01 a 04) se conservan íntegras en este expediente.

## Tabla de equivalencias con el proyecto normal

| Proyecto normal (ShopAPI) | Expediente policial (MP) |
|---|---|
| `User` | `Detective` |
| `Category` | `Delito` |
| `Product` | `Evidencia` |
| `Order` / `OrderItem` | `Expediente` / `ItemExpediente` |
| `/api/categories/` | `/api/delitos/` |
| `user_id` (en el token) | `detective_id` |
| sufijo de archivos `.py` | sufijo `_mp.py` |

## Puesta en marcha

```bash
cp .env.example .env      # ajusta SECRET_KEY; deja DEBUG=true para las pruebas
uv sync
uv run uvicorn app.main_mp:app --reload
```

## Verificación de la evidencia (pruebas)

```bash
uv run pytest tests/ -q          # 20 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
