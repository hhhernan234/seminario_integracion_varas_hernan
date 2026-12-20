# app/infrastructure/persistence/delito_repository_impl_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.domain.entities.delito_mp import Delito
from app.domain.repositories.delito_repository_mp import DelitoFilters, DelitoRepository
from app.domain.value_objects_mp import Page
from app.infrastructure.db.models_mp import DelitoModel
from app.infrastructure.persistence.mappers_mp import delito_to_entity

ORDERING_FIELDS = {
    "nombre": DelitoModel.nombre,
    "-nombre": DelitoModel.nombre.desc(),
    "creado_en": DelitoModel.creado_en,
    "-creado_en": DelitoModel.creado_en.desc(),
}


class SqlAlchemyDelitoRepository(DelitoRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, delito_id: int) -> Delito | None:
        model = self.db.get(DelitoModel, delito_id)
        return delito_to_entity(model) if model else None

    def exists_by_nombre(self, nombre: str, exclude_id: int | None = None) -> bool:
        stmt = select(DelitoModel.id).where(func.lower(DelitoModel.nombre) == nombre.lower())
        if exclude_id is not None:
            stmt = stmt.where(DelitoModel.id != exclude_id)
        return self.db.scalar(stmt) is not None

    def exists_by_slug(self, slug: str, exclude_id: int | None = None) -> bool:
        stmt = select(DelitoModel.id).where(DelitoModel.slug == slug)
        if exclude_id is not None:
            stmt = stmt.where(DelitoModel.id != exclude_id)
        return self.db.scalar(stmt) is not None

    def add(self, delito: Delito) -> Delito:
        model = DelitoModel(
            nombre=delito.nombre,
            slug=delito.slug,
            descripcion=delito.descripcion,
            activo=delito.activo,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return delito_to_entity(model)

    def update(self, delito: Delito) -> Delito:
        model = self.db.get(DelitoModel, delito.id)
        assert model is not None
        model.nombre = delito.nombre
        model.slug = delito.slug
        model.descripcion = delito.descripcion
        model.activo = delito.activo
        self.db.commit()
        self.db.refresh(model)
        return delito_to_entity(model)

    def delete(self, delito: Delito) -> None:
        model = self.db.get(DelitoModel, delito.id)
        if model is not None:
            self.db.delete(model)
            self.db.commit()

    def list(self, filters: DelitoFilters, page: int, page_size: int) -> Page[Delito]:
        stmt = select(DelitoModel)

        if filters.nombre:
            stmt = stmt.where(DelitoModel.nombre.ilike(f"%{filters.nombre}%"))
        if filters.activo is not None:
            stmt = stmt.where(DelitoModel.activo == filters.activo)
        if filters.search:
            patron = f"%{filters.search}%"
            stmt = stmt.where(
                or_(DelitoModel.nombre.ilike(patron), DelitoModel.descripcion.ilike(patron))
            )

        stmt = stmt.order_by(ORDERING_FIELDS.get(filters.ordering or "", DelitoModel.nombre))

        total = self.db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        offset = (page - 1) * page_size
        models = self.db.scalars(stmt.offset(offset).limit(page_size)).all()

        return Page(
            items=[delito_to_entity(m) for m in models],
            total=total,
            page=page,
            page_size=page_size,
        )

    def list_all(self) -> list[Delito]:
        models = self.db.scalars(select(DelitoModel)).all()
        return [delito_to_entity(m) for m in models]
