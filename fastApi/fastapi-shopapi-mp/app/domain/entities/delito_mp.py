# app/domain/entities/delito_mp.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Delito:
    """Tipo de delito (robo, fraude, homicidio...). Reemplaza a Category."""

    id: int | None
    nombre: str
    slug: str
    descripcion: str = ""
    activo: bool = True
    creado_en: datetime | None = None
