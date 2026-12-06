# app/presentation/main_mp.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.infrastructure.config_mp import settings
from app.presentation.api.routers import debug_mp, health_mp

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

app.include_router(health_mp.router, prefix="/api")
app.include_router(debug_mp.router, prefix="/api")

settings.MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
app.mount(settings.MEDIA_URL, StaticFiles(directory=settings.MEDIA_ROOT), name="media")
