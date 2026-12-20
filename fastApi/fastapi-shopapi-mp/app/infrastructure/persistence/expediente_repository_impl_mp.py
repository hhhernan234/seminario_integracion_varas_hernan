# app/infrastructure/persistence/expediente_repository_impl_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.domain.entities.expediente_mp import Expediente
from app.domain.repositories.expediente_repository_mp import ExpedienteFilters, ExpedienteRepository
from app.domain.value_objects_mp import Page
from app.infrastructure.db.models_mp import ItemExpedienteModel, ExpedienteModel
from app.infrastructure.persistence.mappers_mp import expediente_to_entity

ORDERING_FIELDS = {
    "creado_en": ExpedienteModel.creado_en,
    "-creado_en": ExpedienteModel.creado_en.desc(),
    "total": ExpedienteModel.total,
    "-total": ExpedienteModel.total.desc(),
}

_LOAD_OPTIONS = (
    joinedload(ExpedienteModel.detective),
    joinedload(ExpedienteModel.items).joinedload(ItemExpedienteModel.evidencia),
)


class SqlAlchemyExpedienteRepository(ExpedienteRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, expediente_id: int) -> Expediente | None:
        model = self.db.scalar(
            select(ExpedienteModel).options(*_LOAD_OPTIONS).where(ExpedienteModel.id == expediente_id)
        )
        return expediente_to_entity(model) if model else None

    def add(self, expediente: Expediente) -> Expediente:
        model = ExpedienteModel(detective_id=expediente.detective_id, estado=expediente.estado, total=expediente.total)
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self.get_by_id(model.id)  # type: ignore[return-value]

    def update(self, expediente: Expediente) -> Expediente:
        model = self.db.get(ExpedienteModel, expediente.id)
        assert model is not None
        model.estado = expediente.estado
        model.total = expediente.total

        existentes = {item.id: item for item in model.items}
        ids_deseados = {item.id for item in expediente.items if item.id is not None}
        for item_id, item_model in list(existentes.items()):
            if item_id not in ids_deseados:
                self.db.delete(item_model)

        for item in expediente.items:
            if item.id is not None and item.id in existentes:
                item_model = existentes[item.id]
                item_model.cantidad = item.cantidad
                item_model.valor_unitario = item.valor_unitario
            else:
                nuevo = ItemExpedienteModel(
                    expediente_id=model.id,
                    evidencia_id=item.evidencia_id,
                    cantidad=item.cantidad,
                    valor_unitario=item.valor_unitario,
                )
                self.db.add(nuevo)

        self.db.commit()
        return self.get_by_id(model.id)  # type: ignore[return-value]

    def delete(self, expediente: Expediente) -> None:
        model = self.db.get(ExpedienteModel, expediente.id)
        if model is not None:
            self.db.delete(model)
            self.db.commit()

    def list(self, filters: ExpedienteFilters, page: int, page_size: int) -> Page[Expediente]:
        stmt = select(ExpedienteModel).options(*_LOAD_OPTIONS)

        if filters.detective_id is not None:
            stmt = stmt.where(ExpedienteModel.detective_id == filters.detective_id)
        if filters.estado:
            stmt = stmt.where(ExpedienteModel.estado == filters.estado)
        if filters.from_date is not None:
            stmt = stmt.where(func.date(ExpedienteModel.creado_en) >= filters.from_date)
        if filters.to_date is not None:
            stmt = stmt.where(func.date(ExpedienteModel.creado_en) <= filters.to_date)

        orden = ORDERING_FIELDS.get(filters.ordering or "", ExpedienteModel.creado_en.desc())
        stmt = stmt.order_by(orden)

        total = self.db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        offset = (page - 1) * page_size
        models = self.db.scalars(stmt.offset(offset).limit(page_size)).unique().all()

        return Page(
            items=[expediente_to_entity(m) for m in models],
            total=total,
            page=page,
            page_size=page_size,
        )

    def list_all(self) -> list[Expediente]:
        models = self.db.scalars(select(ExpedienteModel).options(*_LOAD_OPTIONS)).unique().all()
        return [expediente_to_entity(m) for m in models]

    def count_by_detective(self, detective_id: int) -> int:
        return (
            self.db.scalar(
                select(func.count()).select_from(ExpedienteModel).where(ExpedienteModel.detective_id == detective_id)
            )
            or 0
        )
