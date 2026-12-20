# app/domain/repositories/evidencia_repository_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal

from app.domain.entities.evidencia_mp import Evidencia
from app.domain.value_objects_mp import Page


@dataclass
class EvidenciaFilters:
    nombre: str | None = None
    valor_min: Decimal | None = None
    valor_max: Decimal | None = None
    cantidad_min: int | None = None
    cantidad_max: int | None = None
    delito_id: int | None = None
    delito_nombre: str | None = None
    activa: bool | None = None
    search: str | None = None
    ordering: str | None = None


class EvidenciaRepository(ABC):
    @abstractmethod
    def get_by_id(self, evidencia_id: int) -> Evidencia | None: ...

    @abstractmethod
    def add(self, evidencia: Evidencia) -> Evidencia: ...

    @abstractmethod
    def update(self, evidencia: Evidencia) -> Evidencia: ...

    @abstractmethod
    def delete(self, evidencia: Evidencia) -> None: ...

    @abstractmethod
    def list(self, filters: EvidenciaFilters, page: int, page_size: int) -> Page[Evidencia]: ...

    @abstractmethod
    def list_en_custodia(self, page: int, page_size: int) -> Page[Evidencia]:
        """Evidencias en custodia (cantidad > 0) y activas, ordenadas por nombre."""

    @abstractmethod
    def list_activas_por_delito(
        self, delito_id: int, page: int, page_size: int
    ) -> Page[Evidencia]: ...

    @abstractmethod
    def count_activas_por_delito(self, delito_id: int) -> int: ...

    @abstractmethod
    def list_activas(self) -> list[Evidencia]: ...

    @abstractmethod
    def count_inactivas(self) -> int: ...
