# app/infrastructure/persistence/evidencia_repository_impl_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, joinedload

from app.domain.entities.evidencia_mp import Evidencia
from app.domain.repositories.evidencia_repository_mp import EvidenciaFilters, EvidenciaRepository
from app.domain.value_objects_mp import Page
from app.infrastructure.db.models_mp import DelitoModel, EvidenciaModel
from app.infrastructure.persistence.mappers_mp import evidencia_to_entity

ORDERING_FIELDS = {
    "nombre": EvidenciaModel.nombre,
    "-nombre": EvidenciaModel.nombre.desc(),
    "valor": EvidenciaModel.valor,
    "-valor": EvidenciaModel.valor.desc(),
    "cantidad": EvidenciaModel.cantidad,
    "-cantidad": EvidenciaModel.cantidad.desc(),
    "creado_en": EvidenciaModel.creado_en,
    "-creado_en": EvidenciaModel.creado_en.desc(),
}


class SqlAlchemyEvidenciaRepository(EvidenciaRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, evidencia_id: int) -> Evidencia | None:
        model = self.db.get(EvidenciaModel, evidencia_id)
        return evidencia_to_entity(model) if model else None

    def add(self, evidencia: Evidencia) -> Evidencia:
        model = EvidenciaModel(
            nombre=evidencia.nombre,
            descripcion=evidencia.descripcion,
            valor=evidencia.valor,
            cantidad=evidencia.cantidad,
            activa=evidencia.activa,
            imagen=evidencia.imagen,
            delito_id=evidencia.delito_id,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return evidencia_to_entity(model)

    def update(self, evidencia: Evidencia) -> Evidencia:
        model = self.db.get(EvidenciaModel, evidencia.id)
        assert model is not None
        model.nombre = evidencia.nombre
        model.descripcion = evidencia.descripcion
        model.valor = evidencia.valor
        model.cantidad = evidencia.cantidad
        model.activa = evidencia.activa
        model.imagen = evidencia.imagen
        model.delito_id = evidencia.delito_id
        self.db.commit()
        self.db.refresh(model)
        return evidencia_to_entity(model)

    def delete(self, evidencia: Evidencia) -> None:
        model = self.db.get(EvidenciaModel, evidencia.id)
        if model is not None:
            self.db.delete(model)
            self.db.commit()

    def _paginate(self, stmt, page: int, page_size: int) -> Page[Evidencia]:
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        offset = (page - 1) * page_size
        models = self.db.scalars(stmt.offset(offset).limit(page_size)).all()
        return Page(
            items=[evidencia_to_entity(m) for m in models],
            total=total,
            page=page,
            page_size=page_size,
        )

    def list(self, filters: EvidenciaFilters, page: int, page_size: int) -> Page[Evidencia]:
        stmt = select(EvidenciaModel).options(joinedload(EvidenciaModel.delito))
        needs_join = bool(filters.delito_nombre or filters.search)
        if needs_join:
            stmt = stmt.outerjoin(DelitoModel, EvidenciaModel.delito_id == DelitoModel.id)

        if filters.nombre:
            stmt = stmt.where(EvidenciaModel.nombre.ilike(f"%{filters.nombre}%"))
        if filters.valor_min is not None:
            stmt = stmt.where(EvidenciaModel.valor >= filters.valor_min)
        if filters.valor_max is not None:
            stmt = stmt.where(EvidenciaModel.valor <= filters.valor_max)
        if filters.cantidad_min is not None:
            stmt = stmt.where(EvidenciaModel.cantidad >= filters.cantidad_min)
        if filters.cantidad_max is not None:
            stmt = stmt.where(EvidenciaModel.cantidad <= filters.cantidad_max)
        if filters.delito_id is not None:
            stmt = stmt.where(EvidenciaModel.delito_id == filters.delito_id)
        if filters.delito_nombre:
            stmt = stmt.where(DelitoModel.nombre.ilike(f"%{filters.delito_nombre}%"))
        if filters.activa is not None:
            stmt = stmt.where(EvidenciaModel.activa == filters.activa)
        if filters.search:
            patron = f"%{filters.search}%"
            stmt = stmt.where(
                or_(
                    EvidenciaModel.nombre.ilike(patron),
                    EvidenciaModel.descripcion.ilike(patron),
                    DelitoModel.nombre.ilike(patron),
                )
            )

        stmt = stmt.order_by(ORDERING_FIELDS.get(filters.ordering or "", EvidenciaModel.nombre))
        return self._paginate(stmt, page, page_size)

    def list_en_custodia(self, page: int, page_size: int) -> Page[Evidencia]:
        stmt = (
            select(EvidenciaModel)
            .options(joinedload(EvidenciaModel.delito))
            .where(EvidenciaModel.cantidad > 0, EvidenciaModel.activa.is_(True))
            .order_by(EvidenciaModel.nombre)
        )
        return self._paginate(stmt, page, page_size)

    def list_activas_por_delito(self, delito_id: int, page: int, page_size: int) -> Page[Evidencia]:
        stmt = (
            select(EvidenciaModel)
            .options(joinedload(EvidenciaModel.delito))
            .where(EvidenciaModel.delito_id == delito_id, EvidenciaModel.activa.is_(True))
            .order_by(EvidenciaModel.nombre)
        )
        return self._paginate(stmt, page, page_size)

    def count_activas_por_delito(self, delito_id: int) -> int:
        return (
            self.db.scalar(
                select(func.count())
                .select_from(EvidenciaModel)
                .where(
                    EvidenciaModel.delito_id == delito_id,
                    EvidenciaModel.activa.is_(True),
                )
            )
            or 0
        )

    def list_activas(self) -> list[Evidencia]:
        models = self.db.scalars(
            select(EvidenciaModel)
            .options(joinedload(EvidenciaModel.delito))
            .where(EvidenciaModel.activa.is_(True))
        ).all()
        return [evidencia_to_entity(m) for m in models]

    def count_inactivas(self) -> int:
        return (
            self.db.scalar(
                select(func.count())
                .select_from(EvidenciaModel)
                .where(EvidenciaModel.activa.is_(False))
            )
            or 0
        )
