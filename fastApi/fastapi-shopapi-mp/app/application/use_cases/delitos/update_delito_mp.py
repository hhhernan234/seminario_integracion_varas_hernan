# app/application/use_cases/delitos/update_delito_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from typing import Any

from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.exceptions_mp import FieldValidationError, NotFoundError
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository
from app.domain.services.slugifier_mp import slugify


class UpdateDelitoUseCase:
    """PATCH: solo aplica los campos presentes en `changes` (como
    `model_dump(exclude_unset=True)` del lado de presentación)."""

    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(self, delito_id: int, changes: dict[str, Any]) -> DelitoView:
        delito = self.delitos.get_by_id(delito_id)
        if delito is None:
            raise NotFoundError("Not found.")

        if "nombre" in changes and not self._nombre_disponible(changes["nombre"], delito_id):
            raise FieldValidationError({"nombre": ["Ya existe un delito con este nombre."]})

        if "slug" in changes and changes["slug"]:
            changes["slug"] = slugify(changes["slug"])

        for campo, valor in changes.items():
            setattr(delito, campo, valor)

        actualizada = self.delitos.update(delito)
        return DelitoView(actualizada, self.evidencias.count_activas_por_delito(delito_id))

    def _nombre_disponible(self, nombre: str, exclude_id: int) -> bool:
        return not self.delitos.exists_by_nombre(nombre, exclude_id=exclude_id)
