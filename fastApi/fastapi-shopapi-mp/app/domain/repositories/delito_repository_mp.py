# app/domain/repositories/delito_repository_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.domain.entities.delito_mp import Delito
from app.domain.value_objects_mp import Page


@dataclass
class DelitoFilters:
    nombre: str | None = None
    activo: bool | None = None
    search: str | None = None
    ordering: str | None = None


class DelitoRepository(ABC):
    @abstractmethod
    def get_by_id(self, delito_id: int) -> Delito | None: ...

    @abstractmethod
    def exists_by_nombre(self, nombre: str, exclude_id: int | None = None) -> bool: ...

    @abstractmethod
    def exists_by_slug(self, slug: str, exclude_id: int | None = None) -> bool: ...

    @abstractmethod
    def add(self, delito: Delito) -> Delito: ...

    @abstractmethod
    def update(self, delito: Delito) -> Delito: ...

    @abstractmethod
    def delete(self, delito: Delito) -> None: ...

    @abstractmethod
    def list(self, filters: DelitoFilters, page: int, page_size: int) -> Page[Delito]: ...

    @abstractmethod
    def list_all(self) -> list[Delito]: ...
