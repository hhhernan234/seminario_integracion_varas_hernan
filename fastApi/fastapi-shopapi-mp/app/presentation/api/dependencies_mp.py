# app/presentation/api/dependencies_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
"""Composition root del expediente policial (Detective Hernán Varas): aquí, y
solo aquí, se conectan las implementaciones concretas (SQLAlchemy, bcrypt,
JWT...) con los casos de uso que dependen de sus interfaces. Los routers no
instancian nada directamente."""

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.use_cases.auth.confirm_password_reset_mp import ConfirmPasswordResetUseCase
from app.application.use_cases.auth.login_mp import LoginUseCase
from app.application.use_cases.auth.logout_mp import LogoutUseCase
from app.application.use_cases.auth.refresh_token_mp import RefreshTokenUseCase
from app.application.use_cases.auth.register_detective_mp import RegisterDetectiveUseCase
from app.application.use_cases.auth.request_password_reset_mp import RequestPasswordResetUseCase
from app.application.use_cases.auth.resolve_current_detective_mp import ResolveCurrentDetectiveUseCase
from app.application.use_cases.auth.verify_token_mp import VerifyTokenUseCase
from app.domain.entities.detective_mp import Detective
from app.domain.exceptions_mp import PermissionDeniedError
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.repositories.password_reset_repository_mp import PasswordResetRepository
from app.domain.repositories.token_blacklist_repository_mp import TokenBlacklistRepository
from app.domain.services.email_sender_mp import EmailSender
from app.domain.services.password_hasher_mp import PasswordHasher
from app.domain.services.token_service_mp import TokenService
from app.infrastructure.config_mp import settings
from app.infrastructure.db.database_mp import get_db
from app.infrastructure.email.console_smtp_email_sender_mp import ConsoleSmtpEmailSender
from app.infrastructure.persistence.detective_repository_impl_mp import SqlAlchemyDetectiveRepository
from app.infrastructure.persistence.password_reset_repository_impl_mp import (
    SqlAlchemyPasswordResetRepository,
)
from app.infrastructure.persistence.token_blacklist_repository_impl_mp import (
    SqlAlchemyTokenBlacklistRepository,
)
from app.infrastructure.security.bcrypt_password_hasher_mp import BcryptPasswordHasher
from app.infrastructure.security.jose_token_service_mp import JoseTokenService

_bearer_scheme = HTTPBearer()

__all__ = ["get_db"]

# ── Servicios (sin estado por-request, se pueden instanciar una sola vez) ──

_password_hasher = BcryptPasswordHasher()
_token_service = JoseTokenService()
_email_sender = ConsoleSmtpEmailSender()


def get_password_hasher() -> PasswordHasher:
    return _password_hasher


def get_token_service() -> TokenService:
    return _token_service


def get_email_sender() -> EmailSender:
    return _email_sender

# ── Repositorios (dependen de la sesión de BD, una por request) ───────────


def get_detective_repository(db: Session = Depends(get_db)) -> DetectiveRepository:
    return SqlAlchemyDetectiveRepository(db)


def get_token_blacklist_repository(db: Session = Depends(get_db)) -> TokenBlacklistRepository:
    return SqlAlchemyTokenBlacklistRepository(db)


def get_password_reset_repository(db: Session = Depends(get_db)) -> PasswordResetRepository:
    return SqlAlchemyPasswordResetRepository(db)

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


def get_resolve_current_detective_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    tokens: TokenService = Depends(get_token_service),
) -> ResolveCurrentDetectiveUseCase:
    return ResolveCurrentDetectiveUseCase(detectives, tokens)


def get_refresh_token_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    blacklist: TokenBlacklistRepository = Depends(get_token_blacklist_repository),
    tokens: TokenService = Depends(get_token_service),
) -> RefreshTokenUseCase:
    return RefreshTokenUseCase(detectives, blacklist, tokens)


def get_verify_token_use_case(
    blacklist: TokenBlacklistRepository = Depends(get_token_blacklist_repository),
    tokens: TokenService = Depends(get_token_service),
) -> VerifyTokenUseCase:
    return VerifyTokenUseCase(blacklist, tokens)


def get_logout_use_case(
    blacklist: TokenBlacklistRepository = Depends(get_token_blacklist_repository),
    tokens: TokenService = Depends(get_token_service),
) -> LogoutUseCase:
    return LogoutUseCase(blacklist, tokens)


def get_request_password_reset_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    reset_tokens: PasswordResetRepository = Depends(get_password_reset_repository),
) -> RequestPasswordResetUseCase:
    return RequestPasswordResetUseCase(
        detectives, reset_tokens, frontend_url=settings.FRONTEND_URL, debug=settings.debug
    )


def get_confirm_password_reset_use_case(
    detectives: DetectiveRepository = Depends(get_detective_repository),
    reset_tokens: PasswordResetRepository = Depends(get_password_reset_repository),
    hasher: PasswordHasher = Depends(get_password_hasher),
) -> ConfirmPasswordResetUseCase:
    return ConfirmPasswordResetUseCase(detectives, reset_tokens, hasher)

# ── Dependencias de autenticación/autorización HTTP ────────────────────────


def get_current_detective(
    credentials: HTTPAuthorizationCredentials = Depends(_bearer_scheme),
    use_case: ResolveCurrentDetectiveUseCase = Depends(get_resolve_current_detective_use_case),
) -> Detective:
    return use_case.execute(credentials.credentials)


def require_staff_detective(detective: Detective = Depends(get_current_detective)) -> Detective:
    if not detective.is_staff:
        raise PermissionDeniedError()
    return detective


def staff_write_or_read(
    request: Request, detective: Detective = Depends(get_current_detective)
) -> Detective:
    if request.method in ("GET", "HEAD", "OPTIONS"):
        return detective
    if not detective.is_staff:
        raise PermissionDeniedError()
    return detective
