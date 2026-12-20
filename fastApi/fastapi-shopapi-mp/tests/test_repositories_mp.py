# tests/test_repositories_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from app.domain.entities.delito_mp import Delito
from app.domain.entities.detective_mp import Detective
from app.domain.entities.evidencia_mp import Evidencia
from app.domain.entities.expediente_mp import Expediente, ItemExpediente
from app.domain.entities.password_reset_token_mp import PasswordResetToken
from app.domain.repositories.delito_repository_mp import DelitoFilters
from app.domain.repositories.evidencia_repository_mp import EvidenciaFilters
from app.infrastructure.persistence.delito_repository_impl_mp import SqlAlchemyDelitoRepository
from app.infrastructure.persistence.detective_repository_impl_mp import SqlAlchemyDetectiveRepository
from app.infrastructure.persistence.evidencia_repository_impl_mp import SqlAlchemyEvidenciaRepository
from app.infrastructure.persistence.expediente_repository_impl_mp import SqlAlchemyExpedienteRepository
from app.infrastructure.persistence.password_reset_repository_impl_mp import (
    SqlAlchemyPasswordResetRepository,
)
from app.infrastructure.persistence.token_blacklist_repository_impl_mp import (
    SqlAlchemyTokenBlacklistRepository,
)


def _nuevo_detective(repo, username, email, **extra):
    return repo.add(
        Detective(
            id=None,
            username=username,
            email=email,
            hashed_password="x",
            date_joined=datetime.now(timezone.utc),
            **extra,
        )
    )


def test_delito_repository_crud_y_unicidad(db_session):
    repo = SqlAlchemyDelitoRepository(db_session)
    creado = repo.add(Delito(id=None, nombre="Homicidio", slug="homicidio"))
    assert creado.id is not None
    assert repo.exists_by_nombre("Homicidio") is True
    assert repo.exists_by_nombre("Homicidio", exclude_id=creado.id) is False
    pagina = repo.list(DelitoFilters(), page=1, page_size=10)
    assert pagina.total == 1


def test_evidencia_repository_list_en_custodia(db_session):
    delito_repo = SqlAlchemyDelitoRepository(db_session)
    delito = delito_repo.add(Delito(id=None, nombre="Robo", slug="robo"))

    evidencia_repo = SqlAlchemyEvidenciaRepository(db_session)
    en_custodia = evidencia_repo.add(
        Evidencia(id=None, nombre="Huellas dactilares", valor=Decimal("20.00"), delito_id=delito.id, cantidad=5)
    )
    evidencia_repo.add(
        Evidencia(id=None, nombre="Muestra extraviada", valor=Decimal("5.00"), delito_id=delito.id, cantidad=0)
    )

    pagina = evidencia_repo.list_en_custodia(page=1, page_size=10)
    assert pagina.total == 1
    assert pagina.items[0].id == en_custodia.id

    todas = evidencia_repo.list(EvidenciaFilters(), page=1, page_size=10)
    assert todas.total == 2
    assert evidencia_repo.count_activas_por_delito(delito.id) == 2


def test_detective_repository_stats(db_session):
    repo = SqlAlchemyDetectiveRepository(db_session)
    _nuevo_detective(repo, "hernan_varas", "hernan.varas@policia.com", is_staff=True)
    _nuevo_detective(repo, "detective_ana", "ana@policia.com")
    stats = repo.get_stats()
    assert stats.total == 2
    assert stats.staff == 1
    assert repo.get_by_username("hernan_varas") is not None


def test_expediente_repository_agregar_item_y_recalcular_total(db_session):
    detective = _nuevo_detective(
        SqlAlchemyDetectiveRepository(db_session), "hernan_varas", "hernan.varas@policia.com"
    )
    delito = SqlAlchemyDelitoRepository(db_session).add(Delito(id=None, nombre="Fraude", slug="fraude"))
    evidencia = SqlAlchemyEvidenciaRepository(db_session).add(
        Evidencia(id=None, nombre="Documento falsificado", valor=Decimal("15.00"), delito_id=delito.id, cantidad=10)
    )

    expediente_repo = SqlAlchemyExpedienteRepository(db_session)
    expediente = expediente_repo.add(Expediente(id=None, detective_id=detective.id))
    expediente.items.append(
        ItemExpediente(
            id=None,
            expediente_id=expediente.id,
            evidencia_id=evidencia.id,
            cantidad=2,
            valor_unitario=evidencia.valor,
        )
    )
    expediente.recalcular_total()
    actualizado = expediente_repo.update(expediente)

    assert actualizado.total == Decimal("30.00")
    assert actualizado.num_items == 1
    assert actualizado.estado == "abierto"
    assert expediente_repo.count_by_detective(detective.id) == 1


def test_password_reset_repository_valido_y_usado(db_session):
    detective = _nuevo_detective(
        SqlAlchemyDetectiveRepository(db_session), "detective_reset", "reset@policia.com"
    )
    repo = SqlAlchemyPasswordResetRepository(db_session)
    ahora = datetime.now(timezone.utc)
    creado = repo.add(
        PasswordResetToken(
            id=None,
            detective_id=detective.id,
            token_hash="hash123",
            expires_at=ahora + timedelta(hours=1),
        )
    )
    assert repo.get_valid(detective.id, "hash123", ahora) is not None
    creado.used_at = ahora
    repo.mark_used(creado)
    assert repo.get_valid(detective.id, "hash123", ahora) is None


def test_token_blacklist_repository(db_session):
    repo = SqlAlchemyTokenBlacklistRepository(db_session)
    assert repo.exists("abc") is False
    repo.add("abc")
    assert repo.exists("abc") is True
