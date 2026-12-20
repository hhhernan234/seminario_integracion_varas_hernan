# app/application/use_cases/delitos/create_delito_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.entities.delito_mp import Delito
from app.domain.exceptions_mp import FieldValidationError, PlainDetailError
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.services.slugifier_mp import slugify


class CreateDelitoUseCase:
    def __init__(self, delitos: DelitoRepository) -> None:
        self.delitos = delitos

    def execute(
        self, nombre: str, slug: str | None, descripcion: str, activo: bool
    ) -> DelitoView:
        if self.delitos.exists_by_nombre(nombre):
            raise FieldValidationError({"nombre": ["Ya existe un delito con este nombre."]})

        slug_final = slugify(slug) if slug else slugify(nombre)
        if self.delitos.exists_by_slug(slug_final):
            raise PlainDetailError("Ya existe un delito con este slug.")

        creada = self.delitos.add(
            Delito(id=None, nombre=nombre, slug=slug_final, descripcion=descripcion, activo=activo)
        )
        return DelitoView(creada, total_evidencias=0)
