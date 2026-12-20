# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 06 — Alta y acceso de detectives (bcrypt + JWT) y composition root

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-06 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-06-REGISTER-LOGIN` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **27 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se crean los casos de uso `RegisterDetectiveUseCase` y `LoginUseCase`.
2. Se implementan los adaptadores de seguridad: `BcryptPasswordHasher` y `JoseTokenService`.
3. Se publican `POST /api/auth/register/` y `POST /api/auth/login/`.
4. Se registra el traductor de errores (`error_handlers_mp.py`) y se abre el **composition root** (`dependencies_mp.py`).
5. Se agrega `tests/test_auth_mp.py` (alta, duplicados, credenciales inválidas).

Las diligencias de las ramas anteriores (01 a 05) se conservan íntegras en este expediente.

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
uv run pytest tests/ -q          # 27 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
