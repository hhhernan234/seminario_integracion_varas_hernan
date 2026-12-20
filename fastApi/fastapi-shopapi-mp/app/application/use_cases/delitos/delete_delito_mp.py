# app/application/use_cases/delitos/delete_delito_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.exceptions_mp import NotFoundError
from app.domain.repositories.delito_repository_mp import DelitoRepository


class DeleteDelitoUseCase:
    def __init__(self, delitos: DelitoRepository) -> None:
        self.delitos = delitos

    def execute(self, delito_id: int) -> None:
        delito = self.delitos.get_by_id(delito_id)
        if delito is None:
            raise NotFoundError("Not found.")
        self.delitos.delete(delito)
