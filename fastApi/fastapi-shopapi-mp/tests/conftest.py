# tests/conftest.py
# Expediente policial — a cargo del Detective Hernán Varas
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.infrastructure.db.database_mp import Base, get_db
from app.presentation.main_mp import app

TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function", autouse=True)
def reset_database():
    import app.infrastructure.db.models_mp  # noqa: F401 — registra las tablas en Base.metadata

    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture()
def db_session() -> Session:  # type: ignore
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def staff_client(client: TestClient, db_session: Session):
    """Registra al Detective Hernán Varas, lo promueve a staff directamente en
    la BD y devuelve el TestClient con el header Authorization ya puesto."""
    from app.infrastructure.db.models_mp import DetectiveModel

    register = client.post(
        "/api/auth/register/",
        json={
            "username": "hernan_varas",
            "email": "hernan.varas@policia.com",
            "password": "clave12345",
            "password2": "clave12345",
        },
    )
    detective_id = register.json()["detective_id"]

    model = db_session.get(DetectiveModel, detective_id)
    model.is_staff = True
    db_session.commit()

    login = client.post(
        "/api/auth/login/", json={"username": "hernan_varas", "password": "clave12345"}
    )
    access = login.json()["access"]
    client.headers.update({"Authorization": f"Bearer {access}"})
    return client
