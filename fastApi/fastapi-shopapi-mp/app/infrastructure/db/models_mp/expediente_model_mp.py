# app/infrastructure/db/models_mp/expediente_model_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.db.database_mp import Base

if TYPE_CHECKING:
    from app.infrastructure.db.models_mp.detective_model_mp import DetectiveModel
    from app.infrastructure.db.models_mp.item_expediente_model_mp import ItemExpedienteModel


class ExpedienteModel(Base):
    """Tabla de expedientes policiales a cargo de un detective."""

    __tablename__ = "expedientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    detective_id: Mapped[int] = mapped_column(ForeignKey("detectives.id", ondelete="CASCADE"))
    estado: Mapped[str] = mapped_column(String(20), default="abierto")
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=0)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    detective: Mapped["DetectiveModel"] = relationship()
    items: Mapped[list["ItemExpedienteModel"]] = relationship(
        back_populates="expediente", cascade="all, delete-orphan"
    )
