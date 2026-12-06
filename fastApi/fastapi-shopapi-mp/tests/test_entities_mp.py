# tests/test_entities_mp.py
from decimal import Decimal

from app.domain.entities.evidencia_mp import Evidencia
from app.domain.entities.expediente_mp import Expediente, ItemExpediente


def test_evidencia_valor_con_iva():
    evidencia = Evidencia(id=1, nombre="Huellas dactilares", valor=Decimal("10.00"), delito_id=1)
    assert evidencia.valor_con_iva == 11.5


def test_evidencia_en_custodia():
    assert Evidencia(id=1, nombre="A", valor=Decimal("1"), delito_id=1, cantidad=0).en_custodia is False
    assert Evidencia(id=1, nombre="A", valor=Decimal("1"), delito_id=1, cantidad=5).en_custodia is True


def test_expediente_recalcular_total_suma_items():
    expediente = Expediente(id=1, detective_id=1)
    expediente.items = [
        ItemExpediente(id=1, expediente_id=1, evidencia_id=1, cantidad=2, valor_unitario=Decimal("10.00")),
        ItemExpediente(id=2, expediente_id=1, evidencia_id=2, cantidad=1, valor_unitario=Decimal("5.50")),
    ]
    expediente.recalcular_total()
    assert expediente.total == Decimal("25.50")
    assert expediente.num_items == 2


def test_expediente_buscar_item_por_evidencia():
    expediente = Expediente(id=1, detective_id=1)
    item = ItemExpediente(id=1, expediente_id=1, evidencia_id=42, cantidad=1, valor_unitario=Decimal("1"))
    expediente.items = [item]
    assert expediente.buscar_item_por_evidencia(42) is item
    assert expediente.buscar_item_por_evidencia(99) is None


def test_item_expediente_subtotal():
    item = ItemExpediente(id=1, expediente_id=1, evidencia_id=1, cantidad=3, valor_unitario=Decimal("4.00"))
    assert item.subtotal == 12.0
