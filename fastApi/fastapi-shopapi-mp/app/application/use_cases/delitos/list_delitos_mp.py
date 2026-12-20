# app/application/use_cases/delitos/list_delitos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.application.use_cases.delitos.dtos_mp import DelitoView
from app.domain.repositories.delito_repository_mp import DelitoFilters, DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository
from app.domain.value_objects_mp import Page


class ListDelitosUseCase:
    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(self, filters: DelitoFilters, page: int, page_size: int) -> Page[DelitoView]:
        pagina = self.delitos.list(filters, page, page_size)
        vistas = [
            DelitoView(c, self.evidencias.count_activas_por_delito(c.id)) for c in pagina.items
        ]
        return Page(items=vistas, total=pagina.total, page=page, page_size=page_size)
