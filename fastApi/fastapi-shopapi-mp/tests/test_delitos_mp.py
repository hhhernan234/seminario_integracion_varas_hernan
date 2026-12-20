# tests/test_delitos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
def test_crear_delito_genera_slug_desde_el_nombre(staff_client):
    response = staff_client.post("/api/delitos/", json={"nombre": "Hurto Agravado y Más"})
    assert response.status_code == 201
    body = response.json()
    assert body["slug"] == "hurto-agravado-y-mas"
    assert body["total_evidencias"] == 0


def test_crear_delito_nombre_duplicado(staff_client):
    staff_client.post("/api/delitos/", json={"nombre": "Homicidio"})
    response = staff_client.post("/api/delitos/", json={"nombre": "Homicidio"})
    assert response.status_code == 400
    assert response.json() == {"nombre": ["Ya existe un delito con este nombre."]}


def test_crear_delito_slug_duplicado_usa_detail_plano(staff_client):
    staff_client.post("/api/delitos/", json={"nombre": "Robo", "slug": "robo"})
    response = staff_client.post("/api/delitos/", json={"nombre": "Robo 2", "slug": "robo"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Ya existe un delito con este slug."}


def test_listar_delitos_sin_token_falla(client, staff_client):
    staff_client.post("/api/delitos/", json={"nombre": "Extorsión"})
    client.headers.pop("Authorization", None)
    response = client.get("/api/delitos/")
    assert response.status_code in (401, 403)  # lectura exige estar autenticado, no ser staff


def test_listar_delitos_devuelve_paginacion_drf(staff_client):
    staff_client.post("/api/delitos/", json={"nombre": "Estafa"})
    response = staff_client.get("/api/delitos/")
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"count", "next", "previous", "results"}
    assert body["count"] == 1
    assert body["results"][0]["nombre"] == "Estafa"


def test_actualizar_delito_patch_parcial(staff_client):
    creado = staff_client.post("/api/delitos/", json={"nombre": "Secuestro"}).json()
    response = staff_client.patch(
        f"/api/delitos/{creado['id']}/", json={"descripcion": "Privación ilegal de la libertad"}
    )
    assert response.status_code == 200
    assert response.json()["descripcion"] == "Privación ilegal de la libertad"
    assert response.json()["nombre"] == "Secuestro"


def test_reemplazar_delito_put_completo(staff_client):
    creado = staff_client.post("/api/delitos/", json={"nombre": "Fraude"}).json()
    response = staff_client.put(
        f"/api/delitos/{creado['id']}/",
        json={
            "nombre": "Fraude Informático",
            "slug": "fraude-informatico",
            "descripcion": "x",
            "activo": False,
        },
    )
    assert response.status_code == 200
    assert response.json()["slug"] == "fraude-informatico"
    assert response.json()["activo"] is False


def test_obtener_delito_inexistente_404(staff_client):
    response = staff_client.get("/api/delitos/999999/")
    assert response.status_code == 404


def test_eliminar_delito(staff_client):
    creado = staff_client.post("/api/delitos/", json={"nombre": "Temporal"}).json()
    response = staff_client.delete(f"/api/delitos/{creado['id']}/")
    assert response.status_code == 204
    assert staff_client.get(f"/api/delitos/{creado['id']}/").status_code == 404


def test_estadisticas_de_delitos(staff_client):
    staff_client.post("/api/delitos/", json={"nombre": "A"})
    staff_client.post("/api/delitos/", json={"nombre": "B", "activo": False})
    response = staff_client.get("/api/delitos/stats/")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 2
    assert body["activos"] == 1
    assert body["inactivos"] == 1


def test_evidencias_de_un_delito(staff_client, db_session):
    from decimal import Decimal

    from app.domain.entities.evidencia_mp import Evidencia
    from app.infrastructure.persistence.evidencia_repository_impl_mp import (
        SqlAlchemyEvidenciaRepository,
    )

    delito = staff_client.post("/api/delitos/", json={"nombre": "Robo a mano armada"}).json()
    SqlAlchemyEvidenciaRepository(db_session).add(
        Evidencia(
            id=None,
            nombre="Casquillo de bala",
            valor=Decimal("12.50"),
            delito_id=delito["id"],
            cantidad=3,
        )
    )

    response = staff_client.get(f"/api/delitos/{delito['id']}/evidencias/")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 1
    assert body["results"][0]["nombre"] == "Casquillo de bala"

    detalle = staff_client.get(f"/api/delitos/{delito['id']}/").json()
    assert detalle["total_evidencias"] == 1
