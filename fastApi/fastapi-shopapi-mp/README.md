# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 07 — Ciclo de vida del token: refresh, verify, logout y /me/

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-07 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-07-REFRESH-TOKEN` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **33 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se agregan `ResolveCurrentDetectiveUseCase`, `RefreshTokenUseCase`, `VerifyTokenUseCase` y `LogoutUseCase`.
2. Se publican `GET /api/auth/me/`, `POST /api/auth/token/refresh/`, `POST /api/auth/token/verify/` y `POST /api/auth/logout/`.
3. El composition root incorpora `get_current_detective`, `require_staff_detective` y `staff_write_or_read`.
4. El refresh token **rota** en cada uso: el anterior queda en la lista negra.
5. Se amplían las pruebas de `tests/test_auth_mp.py`.

Las diligencias de las ramas anteriores (01 a 06) se conservan íntegras en este expediente.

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
uv run pytest tests/ -q          # 33 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
