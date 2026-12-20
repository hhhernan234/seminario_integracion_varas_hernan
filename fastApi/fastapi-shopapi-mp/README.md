# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 09 — Catálogo de delitos: CRUD, estadísticas y evidencias por delito

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-09 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-09-CRUD-DELITOS` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **50 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se agregan siete casos de uso del catálogo de delitos: listar, crear, obtener, actualizar (PATCH), reemplazar (PUT), eliminar y estadísticas, más las evidencias de un delito.
2. Se publican `/api/delitos/`, `/api/delitos/stats/`, `/api/delitos/{id}/` y `/api/delitos/{id}/evidencias/`.
3. Se incorpora la **paginación estilo DRF** (`count / next / previous / results`) y el mapper de presentación.
4. `staff_write_or_read` protege por primera vez un recurso: leer, cualquier detective; escribir, solo staff.
5. Se agrega el fixture `staff_client` (promueve al Detective Hernán Varas a staff) y `tests/test_delitos_mp.py`.

Las diligencias de las ramas anteriores (01 a 08) se conservan íntegras en este expediente.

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
uv run pytest tests/ -q          # 50 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
