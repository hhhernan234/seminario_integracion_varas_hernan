# app/application/use_cases/auth/login_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.auth.dtos_mp import AuthResult
from app.domain.exceptions_mp import UnauthorizedError
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.password_hasher_mp import PasswordHasher
from app.domain.services.token_service_mp import TokenService

_INVALID_CREDENTIALS = "Invalid username or password."


class LoginUseCase:
    def __init__(
        self,
        detectives: DetectiveRepository,
        hasher: PasswordHasher,
        tokens: TokenService,
    ) -> None:
        self.detectives = detectives
        self.hasher = hasher
        self.tokens = tokens

    def execute(self, username: str, password: str) -> AuthResult:
        detective = self.detectives.get_by_username(username)
        if detective is None or not self.hasher.verify(password, detective.hashed_password):
            raise UnauthorizedError(_INVALID_CREDENTIALS)

        return AuthResult(
            detective=detective,
            access=self.tokens.create_access_token(detective),
            refresh=self.tokens.create_refresh_token(detective),
        )
