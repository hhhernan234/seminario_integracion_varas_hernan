# app/application/use_cases/auth/refresh_token_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.auth.dtos_mp import AuthResult
from app.domain.exceptions_mp import InvalidTokenError
from app.domain.repositories.token_blacklist_repository_mp import TokenBlacklistRepository
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.token_service_mp import TokenService

_TOKEN_INVALIDO = "Token is invalid or expired."


class RefreshTokenUseCase:
    def __init__(
        self,
        detectives: DetectiveRepository,
        blacklist: TokenBlacklistRepository,
        tokens: TokenService,
    ) -> None:
        self.detectives = detectives
        self.blacklist = blacklist
        self.tokens = tokens

    def execute(self, refresh_token: str) -> AuthResult:
        try:
            claims = self.tokens.decode(refresh_token)
        except Exception as exc:
            raise InvalidTokenError(_TOKEN_INVALIDO) from exc

        if claims.get("type") != "refresh":
            raise InvalidTokenError(_TOKEN_INVALIDO)

        jti = claims.get("jti")
        if jti is None or self.blacklist.exists(jti):
            raise InvalidTokenError(_TOKEN_INVALIDO)

        detective = self.detectives.get_by_id(int(claims["sub"]))
        if detective is None:
            raise InvalidTokenError(_TOKEN_INVALIDO)

        self.blacklist.add(jti)

        return AuthResult(
            detective=detective,
            access=self.tokens.create_access_token(detective),
            refresh=self.tokens.create_refresh_token(detective),
        )
