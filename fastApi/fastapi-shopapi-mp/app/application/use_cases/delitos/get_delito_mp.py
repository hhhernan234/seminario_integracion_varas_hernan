# app/application/use_cases/delitos/get_delito_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.exceptions_mp import NotFoundError
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository


class GetDelitoUseCase:
    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(self, delito_id: int) -> DelitoView:
        delito = self.delitos.get_by_id(delito_id)
        if delito is None:
            raise NotFoundError("Not found.")
        return DelitoView(delito, self.evidencias.count_activas_por_delito(delito_id))
