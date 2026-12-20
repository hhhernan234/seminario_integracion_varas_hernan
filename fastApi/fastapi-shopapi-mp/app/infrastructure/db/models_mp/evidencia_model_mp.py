# app/infrastructure/db/models_mp/evidencia_model_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.db.database_mp import Base

if TYPE_CHECKING:
    from app.infrastructure.db.models_mp.delito_model_mp import DelitoModel


class EvidenciaModel(Base):
    """Tabla de evidencias recolectadas en los casos."""

    __tablename__ = "evidencias"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(200))
    descripcion: Mapped[str] = mapped_column(default="")
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    cantidad: Mapped[int] = mapped_column(default=0)
    activa: Mapped[bool] = mapped_column(default=True)
    imagen: Mapped[str | None] = mapped_column(String(255), nullable=True)
    delito_id: Mapped[int] = mapped_column(ForeignKey("delitos.id", ondelete="RESTRICT"))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    delito: Mapped["DelitoModel"] = relationship(back_populates="evidencias")
