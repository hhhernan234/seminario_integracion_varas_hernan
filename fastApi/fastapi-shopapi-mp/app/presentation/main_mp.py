# app/presentation/main_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.infrastructure.config_mp import settings
from app.presentation.api.error_handlers_mp import register_exception_handlers
from app.presentation.api.routers import auth_mp, debug_mp, delitos_mp, health_mp

app = FastAPI(
    title="ExpedientesAPI (FastAPI edition) - Hernán Varas",
    description=(
        "API de expedientes policiales: detectives, delitos, evidencias y "
        "expedientes. Reconstrucción contrato-compatible de ShopAPI, consumida "
        "por apps móviles sin modificaciones del lado del cliente. "
        "Implementada con Clean Architecture (Uncle Bob): domain → "
        "application → infrastructure/presentation, con la regla de "
        "dependencia apuntando siempre hacia adentro."
    ),
    version="1.0.0",
    contact={"name": "Detective Hernán Varas", "email": "soporte@expedientes.dev"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

app.include_router(health_mp.router, prefix="/api")
app.include_router(debug_mp.router, prefix="/api")
app.include_router(auth_mp.router, prefix="/api")
app.include_router(delitos_mp.router, prefix="/api")

settings.MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
app.mount(settings.MEDIA_URL, StaticFiles(directory=settings.MEDIA_ROOT), name="media")
