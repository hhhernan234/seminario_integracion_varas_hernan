# app/infrastructure/db/models_mp/item_expediente_model_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.db.database_mp import Base

if TYPE_CHECKING:
    from app.infrastructure.db.models_mp.evidencia_model_mp import EvidenciaModel
    from app.infrastructure.db.models_mp.expediente_model_mp import ExpedienteModel


class ItemExpedienteModel(Base):
    """Evidencia agregada a un expediente (con su cantidad y valor unitario)."""

    __tablename__ = "items_expediente"

    id: Mapped[int] = mapped_column(primary_key=True)
    expediente_id: Mapped[int] = mapped_column(ForeignKey("expedientes.id", ondelete="CASCADE"))
    evidencia_id: Mapped[int] = mapped_column(ForeignKey("evidencias.id", ondelete="RESTRICT"))
    cantidad: Mapped[int] = mapped_column(default=1)
    valor_unitario: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    expediente: Mapped["ExpedienteModel"] = relationship(back_populates="items")
    evidencia: Mapped["EvidenciaModel"] = relationship()
