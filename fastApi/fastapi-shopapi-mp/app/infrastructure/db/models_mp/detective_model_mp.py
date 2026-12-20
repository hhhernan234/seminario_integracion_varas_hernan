# app/infrastructure/db/models_mp/detective_model_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.db.database_mp import Base


class DetectiveModel(Base):
    """Tabla de detectives: quienes tienen a cargo los expedientes."""

    __tablename__ = "detectives"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(150), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    first_name: Mapped[str] = mapped_column(String(150), default="")
    last_name: Mapped[str] = mapped_column(String(150), default="")
    is_staff: Mapped[bool] = mapped_column(default=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    date_joined: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    avatar: Mapped[str | None] = mapped_column(String(255), nullable=True)
