# app/application/use_cases/auth/request_password_reset_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
import logging

from app.domain.repositories.password_reset_repository_mp import PasswordResetRepository
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.password_reset_tokens_mp import encode_uid, generate_reset_token, new_expiry
from app.domain.entities.password_reset_token_mp import PasswordResetToken

logger = logging.getLogger(__name__)

_MENSAJE_GENERICO = "Si el correo está registrado, recibirás un enlace de recuperación."


class RequestPasswordResetUseCase:
    """No revela si el email existe: siempre responde con el mismo mensaje."""

    def __init__(
        self,
        detectives: DetectiveRepository,
        reset_tokens: PasswordResetRepository,
        frontend_url: str,
        debug: bool,
    ) -> None:
        self.detectives = detectives
        self.reset_tokens = reset_tokens
        self.frontend_url = frontend_url
        self.debug = debug

    def execute(self, email: str) -> dict[str, str]:
        detective = self.detectives.get_by_email(email)
        reset_link_dev_only: str | None = None

        if detective is not None and detective.is_active:
            token_plano, token_hash = generate_reset_token()
            self.reset_tokens.add(
                PasswordResetToken(
                    id=None,
                    detective_id=detective.id,
                    token_hash=token_hash,
                    expires_at=new_expiry(),
                )
            )

            uid = encode_uid(detective.id)
            reset_link = f"{self.frontend_url}/password-reset/confirm/?uid={uid}&token={token_plano}"
            logger.info("Enlace de recuperación para %s: %s", detective.email, reset_link)

            if self.debug:
                reset_link_dev_only = reset_link

        body = {"detail": _MENSAJE_GENERICO}
        if reset_link_dev_only:
            body["reset_link_dev_only"] = reset_link_dev_only
        return body
