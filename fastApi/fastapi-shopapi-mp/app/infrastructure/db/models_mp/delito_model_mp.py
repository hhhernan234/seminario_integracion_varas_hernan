# app/infrastructure/db/models_mp/delito_model_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.db.database_mp import Base

if TYPE_CHECKING:
    from app.infrastructure.db.models_mp.evidencia_model_mp import EvidenciaModel


class DelitoModel(Base):
    """Tabla de tipos de delito (robo, fraude, homicidio...)."""

    __tablename__ = "delitos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    slug: Mapped[str] = mapped_column(String(110), unique=True)
    descripcion: Mapped[str] = mapped_column(default="")
    activo: Mapped[bool] = mapped_column(default=True)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    evidencias: Mapped[list["EvidenciaModel"]] = relationship(back_populates="delito")
