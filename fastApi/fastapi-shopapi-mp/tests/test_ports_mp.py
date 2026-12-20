# tests/test_ports_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from app.domain.entities.delito_mp import Delito
from app.domain.repositories.delito_repository_mp import DelitoFilters, DelitoRepository
from app.domain.services.password_reset_tokens_mp import (
    decode_uid,
    encode_uid,
    generate_reset_token,
    hash_token,
)
from app.domain.services.slugifier_mp import slugify
from app.domain.value_objects_mp import Page


def test_slugify_normaliza_acentos_y_espacios():
    assert slugify("Homicidio Calificado y Más") == "homicidio-calificado-y-mas"


def test_encode_decode_uid_roundtrip():
    uid = encode_uid(42)
    assert decode_uid(uid) == 42


def test_decode_uid_invalido_devuelve_none():
    assert decode_uid("!!!no-es-base64!!!") is None


def test_generate_reset_token_hash_es_determinista():
    token_plano, token_hash = generate_reset_token()
    assert hash_token(token_plano) == token_hash


class _InMemoryDelitoRepository(DelitoRepository):
    """Implementación falsa — demuestra que cualquier adaptador que cumpla
    el puerto es intercambiable (DIP/LSP), sin tocar SQLAlchemy ni casos de uso.
    Expediente de práctica del Detective Hernán Varas."""

    def __init__(self) -> None:
        self._items: dict[int, Delito] = {}
        self._next_id = 1

    def get_by_id(self, delito_id):
        return self._items.get(delito_id)

    def exists_by_nombre(self, nombre, exclude_id=None):
        return any(d.nombre == nombre and d.id != exclude_id for d in self._items.values())

    def exists_by_slug(self, slug, exclude_id=None):
        return any(d.slug == slug and d.id != exclude_id for d in self._items.values())

    def add(self, delito):
        delito.id = self._next_id
        self._items[delito.id] = delito
        self._next_id += 1
        return delito

    def update(self, delito):
        self._items[delito.id] = delito
        return delito

    def delete(self, delito):
        del self._items[delito.id]

    def list(self, filters: DelitoFilters, page, page_size):
        items = list(self._items.values())
        return Page(items=items, total=len(items), page=page, page_size=page_size)

    def list_all(self):
        return list(self._items.values())


def test_fake_repository_satisface_el_puerto():
    repo: DelitoRepository = _InMemoryDelitoRepository()
    registrado = repo.add(Delito(id=None, nombre="Homicidio", slug="homicidio"))
    assert registrado.id == 1
    assert repo.exists_by_nombre("Homicidio") is True
    assert repo.get_by_id(1) is registrado
