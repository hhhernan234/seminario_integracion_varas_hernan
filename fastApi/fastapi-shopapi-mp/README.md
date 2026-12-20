# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 08 — Recuperación de credenciales y primer oficio por correo

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-08 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-08-PASSWORD-RESET` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **39 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se agregan `RequestPasswordResetUseCase` y `ConfirmPasswordResetUseCase`.
2. Regla de reserva: **nunca se revela si un correo está registrado** (misma respuesta siempre).
3. Se implementa `ConsoleSmtpEmailSender` (oficio por consola o SMTP) y se registra en el composition root.
4. Se publican `POST /api/auth/password-reset/` y `POST /api/auth/password-reset/confirm/`.
5. Se agrega `tests/test_password_reset_mp.py`. **Requiere `DEBUG=true` en el `.env`.**

Las diligencias de las ramas anteriores (01 a 07) se conservan íntegras en este expediente.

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
uv run pytest tests/ -q          # 39 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
