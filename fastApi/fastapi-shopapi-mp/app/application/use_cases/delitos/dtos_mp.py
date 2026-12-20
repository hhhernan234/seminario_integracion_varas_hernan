# app/application/use_cases/delitos/dtos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from dataclasses import dataclass

from app.domain.entities.delito_mp import Delito


@dataclass
class DelitoView:
    """Un delito junto con su contador de evidencias activas — ese
    contador no es un campo de la entidad, se deriva de otro agregado."""

    delito: Delito
    total_evidencias: int
