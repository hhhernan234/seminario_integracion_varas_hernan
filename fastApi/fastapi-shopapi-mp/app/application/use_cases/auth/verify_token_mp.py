# app/application/use_cases/auth/verify_token_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.exceptions_mp import InvalidTokenError
from app.domain.repositories.token_blacklist_repository_mp import TokenBlacklistRepository
from app.domain.services.token_service_mp import TokenService

_TOKEN_INVALIDO = "Token is invalid or expired."


class VerifyTokenUseCase:
    def __init__(self, blacklist: TokenBlacklistRepository, tokens: TokenService) -> None:
        self.blacklist = blacklist
        self.tokens = tokens

    def execute(self, token: str) -> None:
        try:
            claims = self.tokens.decode(token)
        except Exception as exc:
            raise InvalidTokenError(_TOKEN_INVALIDO) from exc

        jti = claims.get("jti")
        if jti and self.blacklist.exists(jti):
            raise InvalidTokenError(_TOKEN_INVALIDO)
