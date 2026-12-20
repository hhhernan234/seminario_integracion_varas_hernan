# app/presentation/api/schemas/evidencias_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class EvidenciaSummaryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    valor: Decimal
    cantidad: int
    activa: bool
    imagen_url: str | None = None
