# app/application/use_cases/auth/resolve_current_detective_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.entities.detective_mp import Detective
from app.domain.exceptions_mp import UnauthorizedError
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.token_service_mp import TokenService

_CREDENCIALES_INVALIDAS = "Could not validate credentials."


class ResolveCurrentDetectiveUseCase:
    """Decodifica un access token y resuelve el detective autenticado."""

    def __init__(self, detectives: DetectiveRepository, tokens: TokenService) -> None:
        self.detectives = detectives
        self.tokens = tokens

    def execute(self, access_token: str) -> Detective:
        try:
            claims = self.tokens.decode(access_token)
        except Exception as exc:  # InvalidTokenError u otra excepción de jose
            raise UnauthorizedError(_CREDENCIALES_INVALIDAS) from exc

        detective_id = claims.get("sub")
        if detective_id is None:
            raise UnauthorizedError(_CREDENCIALES_INVALIDAS)

        detective = self.detectives.get_by_id(int(detective_id))
        if detective is None:
            raise UnauthorizedError(_CREDENCIALES_INVALIDAS)

        return detective
