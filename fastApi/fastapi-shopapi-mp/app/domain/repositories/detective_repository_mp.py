# app/domain/repositories/detective_repository_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.domain.entities.detective_mp import Detective
from app.domain.value_objects_mp import Page, DetectiveStats


@dataclass
class DetectiveFilters:
    search: str | None = None
    is_staff: bool | None = None
    is_active: bool | None = None
    ordering: str | None = None


class DetectiveRepository(ABC):
    """Puerto: lo que los casos de uso necesitan de la persistencia de detectives.
    La implementación concreta (SQLAlchemy) vive en infrastructure/persistence.
    """

    @abstractmethod
    def get_by_id(self, detective_id: int) -> Detective | None: ...

    @abstractmethod
    def get_by_username(self, username: str) -> Detective | None: ...

    @abstractmethod
    def get_by_email(self, email: str) -> Detective | None: ...

    @abstractmethod
    def exists_by_username(self, username: str, exclude_id: int | None = None) -> bool: ...

    @abstractmethod
    def exists_by_email(self, email: str, exclude_id: int | None = None) -> bool: ...

    @abstractmethod
    def add(self, detective: Detective) -> Detective: ...

    @abstractmethod
    def update(self, detective: Detective) -> Detective: ...

    @abstractmethod
    def delete(self, detective: Detective) -> None: ...

    @abstractmethod
    def list(self, filters: DetectiveFilters, page: int, page_size: int) -> Page[Detective]: ...

    @abstractmethod
    def get_stats(self) -> DetectiveStats: ...
