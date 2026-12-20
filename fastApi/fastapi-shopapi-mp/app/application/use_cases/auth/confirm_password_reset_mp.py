# app/application/use_cases/auth/confirm_password_reset_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from datetime import datetime, timezone

from app.domain.exceptions_mp import FieldValidationError
from app.domain.repositories.password_reset_repository_mp import PasswordResetRepository
from app.domain.repositories.detective_repository_mp import DetectiveRepository
from app.domain.services.password_hasher_mp import PasswordHasher
from app.domain.services.password_reset_tokens_mp import decode_uid, hash_token


class ConfirmPasswordResetUseCase:
    def __init__(
        self,
        detectives: DetectiveRepository,
        reset_tokens: PasswordResetRepository,
        hasher: PasswordHasher,
    ) -> None:
        self.detectives = detectives
        self.reset_tokens = reset_tokens
        self.hasher = hasher

    def execute(
        self, uid: str, token: str, new_password: str, new_password2: str
    ) -> dict[str, str]:
        if len(new_password) < 8:
            raise FieldValidationError(
                {"new_password": ["Ensure this field has at least 8 characters."]}
            )

        detective_id = decode_uid(uid)
        detective = self.detectives.get_by_id(detective_id) if detective_id is not None else None
        if detective is None:
            raise FieldValidationError({"uid": ["Enlace inválido o expirado."]})

        ahora = datetime.now(timezone.utc)
        reset_token = self.reset_tokens.get_valid(detective.id, hash_token(token), ahora)
        if reset_token is None:
            raise FieldValidationError({"token": ["Token inválido o expirado."]})

        if new_password != new_password2:
            raise FieldValidationError({"new_password2": ["Las contraseñas no coinciden."]})

        detective.hashed_password = self.hasher.hash(new_password)
        self.detectives.update(detective)

        reset_token.used_at = ahora
        self.reset_tokens.mark_used(reset_token)

        return {"detail": "Contraseña actualizada correctamente."}
