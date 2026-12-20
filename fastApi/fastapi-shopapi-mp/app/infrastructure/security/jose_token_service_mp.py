# app/infrastructure/security/jose_token_service_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt

from app.domain.entities.detective_mp import Detective
from app.domain.exceptions_mp import InvalidTokenError
from app.domain.services.token_service_mp import TokenService
from app.infrastructure.config_mp import settings


class JoseTokenService(TokenService):
    def __init__(self) -> None:
        self.secret_key = settings.secret_key
        self.algorithm = settings.algorithm
        self.access_expire_minutes = settings.access_token_expire_minutes
        self.refresh_expire_days = settings.refresh_token_expire_days

    def _create_token(self, data: dict[str, Any], expires_delta: timedelta) -> str:
        to_encode = data.copy()
        to_encode["exp"] = datetime.now(timezone.utc) + expires_delta
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    def create_access_token(self, detective: Detective) -> str:
        return self._create_token(
            data={
                "sub": str(detective.id),
                "username": detective.username,
                "email": detective.email,
                "is_staff": detective.is_staff,
                "type": "access",
            },
            expires_delta=timedelta(minutes=self.access_expire_minutes),
        )

    def create_refresh_token(self, detective: Detective) -> str:
        return self._create_token(
            data={"sub": str(detective.id), "type": "refresh", "jti": uuid.uuid4().hex},
            expires_delta=timedelta(days=self.refresh_expire_days),
        )

    def decode(self, token: str) -> dict[str, Any]:
        try:
            return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
        except JWTError as exc:
            raise InvalidTokenError() from exc
