# app/infrastructure/persistence/detective_repository_impl_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from __future__ import annotations

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.domain.entities.detective_mp import Detective
from app.domain.repositories.detective_repository_mp import DetectiveFilters, DetectiveRepository
from app.domain.value_objects_mp import Page, DetectiveStats
from app.infrastructure.db.models_mp import DetectiveModel
from app.infrastructure.persistence.mappers_mp import detective_to_entity

ORDENAMIENTOS_PERMITIDOS = {"id", "username", "date_joined"}


class SqlAlchemyDetectiveRepository(DetectiveRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, detective_id: int) -> Detective | None:
        model = self.db.get(DetectiveModel, detective_id)
        return detective_to_entity(model) if model else None

    def get_by_username(self, username: str) -> Detective | None:
        model = self.db.scalar(select(DetectiveModel).where(DetectiveModel.username == username))
        return detective_to_entity(model) if model else None

    def get_by_email(self, email: str) -> Detective | None:
        model = self.db.scalar(select(DetectiveModel).where(DetectiveModel.email == email))
        return detective_to_entity(model) if model else None

    def exists_by_username(self, username: str, exclude_id: int | None = None) -> bool:
        stmt = select(DetectiveModel.id).where(DetectiveModel.username == username)
        if exclude_id is not None:
            stmt = stmt.where(DetectiveModel.id != exclude_id)
        return self.db.scalar(stmt) is not None

    def exists_by_email(self, email: str, exclude_id: int | None = None) -> bool:
        stmt = select(DetectiveModel.id).where(DetectiveModel.email == email)
        if exclude_id is not None:
            stmt = stmt.where(DetectiveModel.id != exclude_id)
        return self.db.scalar(stmt) is not None

    def add(self, detective: Detective) -> Detective:
        model = DetectiveModel(
            username=detective.username,
            email=detective.email,
            hashed_password=detective.hashed_password,
            first_name=detective.first_name,
            last_name=detective.last_name,
            is_staff=detective.is_staff,
            is_active=detective.is_active,
            date_joined=detective.date_joined,
            avatar=detective.avatar,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return detective_to_entity(model)

    def update(self, detective: Detective) -> Detective:
        model = self.db.get(DetectiveModel, detective.id)
        assert model is not None
        model.username = detective.username
        model.email = detective.email
        model.hashed_password = detective.hashed_password
        model.first_name = detective.first_name
        model.last_name = detective.last_name
        model.is_staff = detective.is_staff
        model.is_active = detective.is_active
        model.avatar = detective.avatar
        self.db.commit()
        self.db.refresh(model)
        return detective_to_entity(model)

    def delete(self, detective: Detective) -> None:
        model = self.db.get(DetectiveModel, detective.id)
        if model is not None:
            self.db.delete(model)
            self.db.commit()

    def list(self, filters: DetectiveFilters, page: int, page_size: int) -> Page[Detective]:
        stmt = select(DetectiveModel)

        if filters.is_staff is not None:
            stmt = stmt.where(DetectiveModel.is_staff == filters.is_staff)
        if filters.is_active is not None:
            stmt = stmt.where(DetectiveModel.is_active == filters.is_active)
        if filters.search:
            patron = f"%{filters.search}%"
            stmt = stmt.where(
                or_(
                    DetectiveModel.username.ilike(patron),
                    DetectiveModel.email.ilike(patron),
                    DetectiveModel.first_name.ilike(patron),
                    DetectiveModel.last_name.ilike(patron),
                )
            )

        orden = filters.ordering if filters.ordering in ORDENAMIENTOS_PERMITIDOS else "id"
        stmt = stmt.order_by(getattr(DetectiveModel, orden))

        total = self.db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        offset = (page - 1) * page_size
        models = self.db.scalars(stmt.offset(offset).limit(page_size)).all()

        return Page(
            items=[detective_to_entity(m) for m in models],
            total=total,
            page=page,
            page_size=page_size,
        )

    def get_stats(self) -> DetectiveStats:
        total = self.db.scalar(select(func.count()).select_from(DetectiveModel)) or 0
        active = (
            self.db.scalar(
                select(func.count()).select_from(DetectiveModel).where(DetectiveModel.is_active.is_(True))
            )
            or 0
        )
        staff = (
            self.db.scalar(
                select(func.count()).select_from(DetectiveModel).where(DetectiveModel.is_staff.is_(True))
            )
            or 0
        )
        return DetectiveStats(total=total, active=active, inactive=total - active, staff=staff)
