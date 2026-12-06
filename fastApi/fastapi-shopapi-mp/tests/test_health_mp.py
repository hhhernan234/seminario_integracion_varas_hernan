# tests/test_health_mp.py


def test_health_check(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_debug_detectives_sample(client):
    response = client.get("/api/_debug/detectives-sample/")
    assert response.status_code == 200
    body = response.json()
    assert body["username"] == "hernan_varas"
    assert body["first_name"] == "Hernán"
    assert "hashed_password" not in body
