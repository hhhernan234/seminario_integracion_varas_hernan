# app/application/use_cases/delitos/list_delito_evidencias_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.entities.evidencia_mp import Evidencia
from app.domain.exceptions_mp import NotFoundError
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository
from app.domain.value_objects_mp import Page


class ListDelitoEvidenciasUseCase:
    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(self, delito_id: int, page: int, page_size: int) -> Page[Evidencia]:
        if self.delitos.get_by_id(delito_id) is None:
            raise NotFoundError("Not found.")
        return self.evidencias.list_activas_por_delito(delito_id, page, page_size)
