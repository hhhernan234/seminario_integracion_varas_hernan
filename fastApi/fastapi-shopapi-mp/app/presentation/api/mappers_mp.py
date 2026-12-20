# app/presentation/api/mappers_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
"""Traduce entidades/vistas de aplicación a los esquemas Pydantic de
respuesta. Construir URLs absolutas de media (que necesitan `MEDIA_URL`) es
un detalle de infraestructura/configuración — por eso vive aquí y no en el
dominio."""

from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.entities.detective_mp import Detective
from app.domain.entities.evidencia_mp import Evidencia
from app.infrastructure.config_mp import settings
from app.presentation.api.schemas.delitos_mp import DelitoOut
from app.presentation.api.schemas.evidencias_mp import EvidenciaSummaryOut


def build_media_url(relative_path: str | None) -> str | None:
    if not relative_path:
        return None
    return f"{settings.MEDIA_URL}/{relative_path}"


def delito_view_to_out(view: DelitoView) -> DelitoOut:
    d = view.delito
    return DelitoOut(
        id=d.id,
        nombre=d.nombre,
        slug=d.slug,
        descripcion=d.descripcion,
        activo=d.activo,
        total_evidencias=view.total_evidencias,
        creado_en=d.creado_en,
    )


def evidencia_to_summary_out(evidencia: Evidencia) -> EvidenciaSummaryOut:
    return EvidenciaSummaryOut(
        id=evidencia.id,
        nombre=evidencia.nombre,
        valor=evidencia.valor,
        cantidad=evidencia.cantidad,
        activa=evidencia.activa,
        imagen_url=build_media_url(evidencia.imagen),
    )


def detective_avatar_url(detective: Detective) -> str | None:
    return build_media_url(detective.avatar)
