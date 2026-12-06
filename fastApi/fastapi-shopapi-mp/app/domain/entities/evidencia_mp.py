# app/domain/entities/evidencia_mp.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.delito_mp import Delito

IVA = Decimal("0.15")


@dataclass
class Evidencia:
    """Evidencia recolectada en un caso. Reemplaza a Product."""

    id: int | None
    nombre: str
    valor: Decimal
    delito_id: int
    descripcion: str = ""
    cantidad: int = 0
    activa: bool = True
    imagen: str | None = None
    delito: Delito | None = None
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None

    @property
    def valor_con_iva(self) -> float:
        """Regla de negocio: IVA del 15 % sobre el valor base de la evidencia."""
        return float(round(self.valor * (1 + IVA), 2))

    @property
    def en_custodia(self) -> bool:
        return self.cantidad > 0
