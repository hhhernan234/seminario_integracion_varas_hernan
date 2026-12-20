# app/infrastructure/persistence/mappers_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
"""Traducción entre modelos ORM (infraestructura) y entidades de dominio del
expediente policial (Detective Hernán Varas). Solo hay funciones *_to_entity:
la traducción inversa la hacen los repositorios al insertar o actualizar."""

from app.domain.entities.blacklisted_token_mp import BlacklistedToken
from app.domain.entities.delito_mp import Delito
from app.domain.entities.detective_mp import Detective
from app.domain.entities.evidencia_mp import Evidencia
from app.domain.entities.expediente_mp import Expediente, ItemExpediente
from app.domain.entities.password_reset_token_mp import PasswordResetToken
from app.infrastructure.db.models_mp import (
    BlacklistedTokenModel,
    DelitoModel,
    DetectiveModel,
    EvidenciaModel,
    ExpedienteModel,
    ItemExpedienteModel,
    PasswordResetTokenModel,
)


def detective_to_entity(model: DetectiveModel) -> Detective:
    return Detective(
        id=model.id,
        username=model.username,
        email=model.email,
        hashed_password=model.hashed_password,
        first_name=model.first_name,
        last_name=model.last_name,
        is_staff=model.is_staff,
        is_active=model.is_active,
        date_joined=model.date_joined,
        avatar=model.avatar,
    )


def delito_to_entity(model: DelitoModel) -> Delito:
    return Delito(
        id=model.id,
        nombre=model.nombre,
        slug=model.slug,
        descripcion=model.descripcion,
        activo=model.activo,
        creado_en=model.creado_en,
    )


def evidencia_to_entity(model: EvidenciaModel, *, with_delito: bool = True) -> Evidencia:
    return Evidencia(
        id=model.id,
        nombre=model.nombre,
        descripcion=model.descripcion,
        valor=model.valor,
        cantidad=model.cantidad,
        activa=model.activa,
        imagen=model.imagen,
        delito_id=model.delito_id,
        delito=delito_to_entity(model.delito) if with_delito and model.delito else None,
        creado_en=model.creado_en,
        actualizado_en=model.actualizado_en,
    )


def item_expediente_to_entity(model: ItemExpedienteModel) -> ItemExpediente:
    return ItemExpediente(
        id=model.id,
        expediente_id=model.expediente_id,
        evidencia_id=model.evidencia_id,
        cantidad=model.cantidad,
        valor_unitario=model.valor_unitario,
        evidencia=evidencia_to_entity(model.evidencia) if model.evidencia else None,
    )


def expediente_to_entity(model: ExpedienteModel) -> Expediente:
    return Expediente(
        id=model.id,
        detective_id=model.detective_id,
        estado=model.estado,
        total=model.total,
        creado_en=model.creado_en,
        actualizado_en=model.actualizado_en,
        detective=detective_to_entity(model.detective) if model.detective else None,
        items=[item_expediente_to_entity(item) for item in model.items],
    )


def password_reset_token_to_entity(model: PasswordResetTokenModel) -> PasswordResetToken:
    return PasswordResetToken(
        id=model.id,
        detective_id=model.detective_id,
        token_hash=model.token_hash,
        expires_at=model.expires_at,
        created_at=model.created_at,
        used_at=model.used_at,
    )


def blacklisted_token_to_entity(model: BlacklistedTokenModel) -> BlacklistedToken:
    return BlacklistedToken(id=model.id, jti=model.jti, blacklisted_at=model.blacklisted_at)
