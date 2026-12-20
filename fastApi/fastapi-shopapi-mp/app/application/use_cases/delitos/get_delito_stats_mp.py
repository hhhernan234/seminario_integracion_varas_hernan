# app/application/use_cases/delitos/get_delito_stats_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.repositories.delito_repository_mp import DelitoRepository
from app.domain.repositories.evidencia_repository_mp import EvidenciaRepository
from app.domain.value_objects_mp import DelitoStats, DelitoStatsDetail


class GetDelitoStatsUseCase:
    def __init__(self, delitos: DelitoRepository, evidencias: EvidenciaRepository) -> None:
        self.delitos = delitos
        self.evidencias = evidencias

    def execute(self) -> DelitoStats:
        delitos = sorted(self.delitos.list_all(), key=lambda c: c.nombre)
        detalle = [
            DelitoStatsDetail(
                id=c.id,
                nombre=c.nombre,
                num_evidencias=self.evidencias.count_activas_por_delito(c.id),
                activo=c.activo,
            )
            for c in delitos
        ]
        return DelitoStats(
            total=len(delitos),
            activos=sum(1 for c in delitos if c.activo),
            inactivos=sum(1 for c in delitos if not c.activo),
            detalle=detalle,
        )
