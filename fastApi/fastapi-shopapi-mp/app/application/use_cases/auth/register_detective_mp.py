# app/application/use_cases/auth/register_detective_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from datetime import datetime, timezone

from app.application.use_cases.auth.dtos_mp import AuthResult
from app.domain.entities.detective_mp import Detective
from app.domain.exceptions_mp import FieldValidationError
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.password_hasher_mp import PasswordHasher
from app.domain.services.token_service_mp import TokenService


class RegisterDetectiveUseCase:
    def __init__(
        self,
        detectives: DetectiveRepository,
        hasher: PasswordHasher,
        tokens: TokenService,
    ) -> None:
        self.detectives = detectives
        self.hasher = hasher
        self.tokens = tokens

    def execute(self, username: str, email: str, password: str, password2: str) -> AuthResult:
        if self.detectives.exists_by_username(username):
            raise FieldValidationError({"username": ["This username is already taken."]})
        if self.detectives.exists_by_email(email):
            raise FieldValidationError({"email": ["This email is already registered."]})
        if password != password2:
            raise FieldValidationError({"password2": ["Passwords do not match."]})

        nuevo_detective = self.detectives.add(
            Detective(
                id=None,
                username=username,
                email=email,
                hashed_password=self.hasher.hash(password),
                date_joined=datetime.now(timezone.utc),
            )
        )

        return AuthResult(
            detective=nuevo_detective,
            access=self.tokens.create_access_token(nuevo_detective),
            refresh=self.tokens.create_refresh_token(nuevo_detective),
        )
