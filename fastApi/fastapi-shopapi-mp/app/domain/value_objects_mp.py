# app/domain/value_objects_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class Page(Generic[T]):
    """Resultado paginado, independiente de HTTP: construir `next`/`previous`
    (que necesitan la URL de la petición) es responsabilidad de la capa de
    presentación."""

    items: list[T]
    total: int
    page: int
    page_size: int


@dataclass
class DetectiveStats:
    total: int
    active: int
    inactive: int
    staff: int


@dataclass
class EvidenciaStats:
    total_activas: int
    total_inactivas: int
    sin_custodia: int
    valor_promedio: float | None
    valor_maximo: Decimal | None
    valor_minimo: Decimal | None
    cantidad_total: int


@dataclass
class DelitoStatsDetail:
    id: int
    nombre: str
    num_evidencias: int
    activo: bool


@dataclass
class DelitoStats:
    total: int
    activos: int
    inactivos: int
    detalle: list[DelitoStatsDetail] = field(default_factory=list)


@dataclass
class ExpedienteStats:
    total_expedientes: int
    valor_total: float
    por_estado: dict[str, int]
