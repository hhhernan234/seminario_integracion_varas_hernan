# app/presentation/api/schemas/delitos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DelitoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    slug: str
    descripcion: str
    activo: bool
    total_evidencias: int
    creado_en: datetime


class DelitoCreate(BaseModel):
    nombre: str
    slug: str | None = None
    descripcion: str = ""
    activo: bool = True


class DelitoUpdate(BaseModel):
    nombre: str | None = None
    slug: str | None = None
    descripcion: str | None = None
    activo: bool | None = None


class DelitoPut(BaseModel):
    nombre: str
    slug: str
    descripcion: str
    activo: bool


class DelitoStatsDetail(BaseModel):
    id: int
    nombre: str
    num_evidencias: int
    activo: bool


class DelitoStatsOut(BaseModel):
    total: int
    activos: int
    inactivos: int
    detalle: list[DelitoStatsDetail]
