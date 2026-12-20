# app/application/use_cases/delitos/replace_delito_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.exceptions_mp import FieldValidationError, NotFoundError
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository
from app.domain.services.slugifier_mp import slugify


class ReplaceDelitoUseCase:
    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(
        self, delito_id: int, nombre: str, slug: str, descripcion: str, activo: bool
    ) -> DelitoView:
        delito = self.delitos.get_by_id(delito_id)
        if delito is None:
            raise NotFoundError("Not found.")

        if self.delitos.exists_by_nombre(nombre, exclude_id=delito_id):
            raise FieldValidationError({"nombre": ["Ya existe un delito con este nombre."]})

        delito.nombre = nombre
        delito.slug = slugify(slug)
        delito.descripcion = descripcion
        delito.activo = activo

        actualizada = self.delitos.update(delito)
        return DelitoView(actualizada, self.evidencias.count_activas_por_delito(delito_id))
