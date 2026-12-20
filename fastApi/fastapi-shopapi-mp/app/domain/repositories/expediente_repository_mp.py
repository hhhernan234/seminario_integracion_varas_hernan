# app/domain/repositories/expediente_repository_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date

from app.domain.entities.expediente_mp import Expediente
from app.domain.value_objects_mp import Page


@dataclass
class ExpedienteFilters:
    estado: str | None = None
    from_date: date | None = None
    to_date: date | None = None
    ordering: str | None = None
    detective_id: int | None = None  # se aplica cuando quien consulta no es staff


class ExpedienteRepository(ABC):
    @abstractmethod
    def get_by_id(self, expediente_id: int) -> Expediente | None: ...

    @abstractmethod
    def add(self, expediente: Expediente) -> Expediente: ...

    @abstractmethod
    def update(self, expediente: Expediente) -> Expediente: ...

    @abstractmethod
    def delete(self, expediente: Expediente) -> None: ...

    @abstractmethod
    def list(self, filters: ExpedienteFilters, page: int, page_size: int) -> Page[Expediente]: ...

    @abstractmethod
    def list_all(self) -> list[Expediente]: ...

    @abstractmethod
    def count_by_detective(self, detective_id: int) -> int: ...
