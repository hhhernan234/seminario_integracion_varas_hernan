# app/domain/repositories/password_reset_repository_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from abc import ABC, abstractmethod
from datetime import datetime

from app.domain.entities.password_reset_token_mp import PasswordResetToken


class PasswordResetRepository(ABC):
    @abstractmethod
    def add(self, token: PasswordResetToken) -> PasswordResetToken: ...

    @abstractmethod
    def get_valid(
        self, detective_id: int, token_hash: str, now: datetime
    ) -> PasswordResetToken | None: ...

    @abstractmethod
    def mark_used(self, token: PasswordResetToken) -> None: ...
