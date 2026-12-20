# tests/test_auth_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
def _registrar(client, username="hernan_varas", email="hernan.varas@policia.com", password="clave12345"):
    return client.post(
        "/api/auth/register/",
        json={
            "username": username,
            "email": email,
            "password": password,
            "password2": password,
        },
    )


def test_register_devuelve_tokens(client):
    response = _registrar(client)
    assert response.status_code == 201
    body = response.json()
    assert body["username"] == "hernan_varas"
    assert "access" in body and "refresh" in body
    assert "detective_id" in body


def test_register_username_duplicado(client):
    _registrar(client)
    response = _registrar(client, email="otro@policia.com")
    assert response.status_code == 400
    assert response.json() == {"username": ["This username is already taken."]}


def test_register_email_duplicado(client):
    _registrar(client)
    response = _registrar(client, username="otro_detective")
    assert response.status_code == 400
    assert response.json() == {"email": ["This email is already registered."]}


def test_register_passwords_distintas(client):
    response = client.post(
        "/api/auth/register/",
        json={
            "username": "detective_bob",
            "email": "bob@policia.com",
            "password": "clave12345",
            "password2": "otraclave",
        },
    )
    assert response.status_code == 400
    assert response.json() == {"password2": ["Passwords do not match."]}


def test_login_correcto(client):
    _registrar(client)
    response = client.post(
        "/api/auth/login/", json={"username": "hernan_varas", "password": "clave12345"}
    )
    assert response.status_code == 200
    assert response.json()["username"] == "hernan_varas"


def test_login_password_incorrecta(client):
    _registrar(client)
    response = client.post(
        "/api/auth/login/", json={"username": "hernan_varas", "password": "incorrecta"}
    )
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid username or password."}


def test_login_detective_inexistente(client):
    response = client.post("/api/auth/login/", json={"username": "nadie", "password": "x"})
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid username or password."}
