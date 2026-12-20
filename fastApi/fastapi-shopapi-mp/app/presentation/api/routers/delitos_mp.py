# app/presentation/api/routers/delitos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from fastapi import APIRouter, Depends, Request

from app.application.use_cases.delitos.create_delito_mp import CreateDelitoUseCase
from app.application.use_cases.delitos.delete_delito_mp import DeleteDelitoUseCase
from app.application.use_cases.delitos.get_delito_mp import GetDelitoUseCase
from app.application.use_cases.delitos.get_delito_stats_mp import GetDelitoStatsUseCase
from app.application.use_cases.delitos.list_delitos_mp import ListDelitosUseCase
from app.application.use_cases.delitos.list_delito_evidencias_mp import (
    ListDelitoEvidenciasUseCase,
)
from app.application.use_cases.delitos.replace_delito_mp import ReplaceDelitoUseCase
from app.application.use_cases.delitos.update_delito_mp import UpdateDelitoUseCase
from app.domain.entities.detective_mp import Detective
from app.domain.repositories.delito_repository_mp import DelitoFilters
from app.presentation.api.dependencies_mp import (
    get_delito_stats_use_case,
    get_create_delito_use_case,
    get_delete_delito_use_case,
    get_get_delito_use_case,
    get_list_delitos_use_case,
    get_list_delito_evidencias_use_case,
    get_replace_delito_use_case,
    get_update_delito_use_case,
    staff_write_or_read,
)
from app.presentation.api.mappers_mp import delito_view_to_out, evidencia_to_summary_out
from app.presentation.api.pagination_mp import PageParams, paginated_response
from app.presentation.api.schemas.delitos_mp import (
    DelitoCreate,
    DelitoOut,
    DelitoPut,
    DelitoStatsOut,
    DelitoUpdate,
)

router = APIRouter(prefix="/delitos", tags=["delitos"])


@router.get("/")
def list_delitos(
    request: Request,
    params: PageParams = Depends(),
    nombre: str | None = None,
    activo: bool | None = None,
    search: str | None = None,
    ordering: str | None = None,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: ListDelitosUseCase = Depends(get_list_delitos_use_case),
) -> dict:
    filtros = DelitoFilters(nombre=nombre, activo=activo, search=search, ordering=ordering)
    pagina = use_case.execute(filtros, params.page, params.page_size)
    return paginated_response(pagina, params, request, delito_view_to_out)


@router.post("/", response_model=DelitoOut, status_code=201)
def create_delito(
    payload: DelitoCreate,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: CreateDelitoUseCase = Depends(get_create_delito_use_case),
) -> DelitoOut:
    vista = use_case.execute(payload.nombre, payload.slug, payload.descripcion, payload.activo)
    return delito_view_to_out(vista)


@router.get("/stats/", response_model=DelitoStatsOut)
def delito_stats(
    _detective: Detective = Depends(staff_write_or_read),
    use_case: GetDelitoStatsUseCase = Depends(get_delito_stats_use_case),
) -> DelitoStatsOut:
    stats = use_case.execute()
    return DelitoStatsOut(
        total=stats.total,
        activos=stats.activos,
        inactivos=stats.inactivos,
        detalle=[
            {"id": d.id, "nombre": d.nombre, "num_evidencias": d.num_evidencias, "activo": d.activo}
            for d in stats.detalle
        ],
    )


@router.get("/{delito_id}/", response_model=DelitoOut)
def get_delito(
    delito_id: int,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: GetDelitoUseCase = Depends(get_get_delito_use_case),
) -> DelitoOut:
    return delito_view_to_out(use_case.execute(delito_id))


@router.patch("/{delito_id}/", response_model=DelitoOut)
def update_delito(
    delito_id: int,
    payload: DelitoUpdate,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: UpdateDelitoUseCase = Depends(get_update_delito_use_case),
) -> DelitoOut:
    cambios = payload.model_dump(exclude_unset=True)
    return delito_view_to_out(use_case.execute(delito_id, cambios))


@router.put("/{delito_id}/", response_model=DelitoOut)
def replace_delito(
    delito_id: int,
    payload: DelitoPut,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: ReplaceDelitoUseCase = Depends(get_replace_delito_use_case),
) -> DelitoOut:
    vista = use_case.execute(
        delito_id, payload.nombre, payload.slug, payload.descripcion, payload.activo
    )
    return delito_view_to_out(vista)


@router.delete("/{delito_id}/", status_code=204)
def delete_delito(
    delito_id: int,
    _detective: Detective = Depends(staff_write_or_read),
    use_case: DeleteDelitoUseCase = Depends(get_delete_delito_use_case),
) -> None:
    use_case.execute(delito_id)


@router.get("/{delito_id}/evidencias/")
def delito_evidencias(
    delito_id: int,
    request: Request,
    params: PageParams = Depends(),
    _detective: Detective = Depends(staff_write_or_read),
    use_case: ListDelitoEvidenciasUseCase = Depends(get_list_delito_evidencias_use_case),
) -> dict:
    pagina = use_case.execute(delito_id, params.page, params.page_size)
    return paginated_response(pagina, params, request, evidencia_to_summary_out)
