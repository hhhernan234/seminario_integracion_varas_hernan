# app/domain/entities/expediente_mp.py
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.detective_mp import Detective
from app.domain.entities.evidencia_mp import Evidencia

ESTADOS_EXPEDIENTE = ["abierto", "en_investigacion", "formalizado", "archivado", "cerrado"]


@dataclass
class ItemExpediente:
    """Evidencia agregada a un expediente. Reemplaza a OrderItem."""

    id: int | None
    expediente_id: int | None
    evidencia_id: int
    cantidad: int
    valor_unitario: Decimal
    evidencia: Evidencia | None = None

    @property
    def subtotal(self) -> float:
        return float(self.valor_unitario) * self.cantidad


@dataclass
class Expediente:
    """Expediente policial a cargo de un detective. Reemplaza a Order."""

    id: int | None
    detective_id: int
    estado: str = "abierto"
    total: Decimal = Decimal("0")
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None
    detective: Detective | None = None
    items: list[ItemExpediente] = field(default_factory=list)

    @property
    def num_items(self) -> int:
        return len(self.items)

    def recalcular_total(self) -> None:
        """Regla de negocio: el total SIEMPRE se deriva de los ítems,
        nunca se acepta un total enviado por el cliente."""
        self.total = sum((item.valor_unitario * item.cantidad for item in self.items), Decimal("0"))

    def buscar_item_por_evidencia(self, evidencia_id: int) -> ItemExpediente | None:
        return next((item for item in self.items if item.evidencia_id == evidencia_id), None)
