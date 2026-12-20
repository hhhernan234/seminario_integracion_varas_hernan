# app/presentation/api/dependencies_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
"""Composition root del expediente policial (Detective Hernán Varas): aquí, y
solo aquí, se conectan las implementaciones concretas (SQLAlchemy, bcrypt,
JWT...) con los casos de uso que dependen de sus interfaces. Los routers no
instancian nada directamente."""

from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.auth.login_mp import LoginUseCase
from app.application.use_cases.auth.register_detective_mp import RegisterDetectiveUseCase
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.password_hasher_mp import PasswordHasher
from app.domain.services.token_service_mp import TokenService
from app.infrastructure.db.database_mp import get_db
from app.infrastructure.persistence.detective_repository_impl_mp import SqlAlchemyDetectiveRepository
from app.infrastructure.security.bcrypt_password_hasher_mp import BcryptPasswordHasher
from app.infrastructure.security.jose_token_service_mp import JoseTokenService

__all__ = ["get_db"]

# ── Servicios (sin estado por-request, se pueden instanciar una sola vez) ──

_password_hasher = BcryptPasswordHasher()
_token_service = JoseTokenService()


def get_password_hasher() -> PasswordHasher:
    return _password_hasher


def get_token_service() -> TokenService:
    return _token_service

# ── Repositorios (dependen de la sesión de BD, una por request) ───────────


def get_detective_repository(db: Session = Depends(get_db)) -> DetectiveRepository:
    return SqlAlchemyDetectiveRepository(db)

# ── Casos de uso ────────────────────────────────────────────────────────


def get_register_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    hasher: PasswordHasher = Depends(get_password_hasher),
    tokens: TokenService = Depends(get_token_service),
) -> RegisterDetectiveUseCase:
    return RegisterDetectiveUseCase(detectives, hasher, tokens)


def get_login_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    hasher: PasswordHasher = Depends(get_password_hasher),
    tokens: TokenService = Depends(get_token_service),
) -> LoginUseCase:
    return LoginUseCase(detectives, hasher, tokens)
