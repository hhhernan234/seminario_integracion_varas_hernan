# app/domain/services/token_service_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from abc import ABC, abstractmethod
from typing import Any

from app.domain.entities.detective_mp import Detective


class TokenService(ABC):
    """Puerto de emisión/validación de JWT. La implementación concreta
    (python-jose) vive en infrastructure/security."""

    @abstractmethod
    def create_access_token(self, detective: Detective) -> str: ...

    @abstractmethod
    def create_refresh_token(self, detective: Detective) -> str: ...

    @abstractmethod
    def decode(self, token: str) -> dict[str, Any]:
        """Lanza `domain.exceptions.InvalidTokenError` si el token no es válido."""
