# EXPEDIENTE FASTAPI-SHOPAPI-MP · Rama 04 — Puertos y vocabulario de errores del caso

| Campo | Detalle |
|---|---|
| **Detective a cargo** | **Hernán Varas** |
| **N.º de expediente** | FASTAPI-SHOPAPI-MP-04 |
| **Rama equivalente** | `FASTAPI-SHOPAPI-04-INTERFACES` (proyecto normal) |
| **Asunto** | API de expedientes policiales con Clean Architecture (domain → application → infrastructure/presentation) |
| **Estado del caso** | Pruebas verificadas: **14 passed** |

## Parte policial

Quien suscribe, Detective **Hernán Varas**, deja constancia de que en la presente
rama se practicaron las siguientes diligencias:

1. Se redactan las **excepciones de dominio** (`app/domain/exceptions_mp.py`): el vocabulario de errores del caso.
2. Se registran los **objetos de valor** (`Page`, `DetectiveStats`, `DelitoStats`, `EvidenciaStats`, `ExpedienteStats`) y el `UploadedFile`.
3. Se establecen los **seis puertos de repositorio**: `DetectiveRepository`, `DelitoRepository`, `EvidenciaRepository`, `ExpedienteRepository`, `PasswordResetRepository` y `TokenBlacklistRepository`.
4. Se establecen los **puertos de servicio**: `PasswordHasher`, `TokenService`, `EmailSender` e `ImageStorage`, más las funciones puras `slugify` y `password_reset_tokens`.
5. Se agrega `tests/test_ports_mp.py` con un repositorio falso en memoria (el puerto es intercambiable).

Las diligencias de las ramas anteriores (01 a 03) se conservan íntegras en este expediente.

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
uv run pytest tests/ -q          # 14 passed
grep -rn "from app.infrastructure\|from app.presentation" app/domain/ app/application/   # no debe devolver nada
```

---
Autor: **Hernán Varas** · Expediente cerrado en esta rama; pasa a la siguiente con todas sus diligencias.
