# app/presentation/api/routers/health_mp.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def health_check() -> dict[str, str]:
    """Endpoint de salud de la API de expedientes policiales (Hernán Varas)."""
    return {"status": "ok", "version": "1.0"}
