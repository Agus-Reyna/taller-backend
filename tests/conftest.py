import os
import tempfile
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.base import Base
from app.main import app
from app.db import session as original_session
from app.core import security as security_module
from sqlalchemy.orm import relationship as sa_relationship
from app.models import client as client_model
from app.models import vehicle as vehicle_model
from app.models import appointment as appointment_model


TEST_SQLITE_FILE = os.path.join(os.path.dirname(__file__), "test.db")
SQLALCHEMY_DATABASE_URL = f"sqlite:///{TEST_SQLITE_FILE}"


engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    # devuelve un payload simple similar a lo que devolvería la dependencia real
    return {"sub": "test@example.com"}


@pytest.fixture(scope="session")
def setup_database():
    if os.path.exists(TEST_SQLITE_FILE):
        os.remove(TEST_SQLITE_FILE)
    if not hasattr(client_model.Client, "appointments"):
        client_model.Client.appointments = sa_relationship(
            "Appointment", back_populates="client", cascade="all, delete-orphan"
        )
    if not hasattr(vehicle_model.Vehicle, "appointments"):
        vehicle_model.Vehicle.appointments = sa_relationship(
            "Appointment", back_populates="vehicle", cascade="all, delete-orphan"
        )

    Base.metadata.create_all(bind=engine)
    yield
    if os.path.exists(TEST_SQLITE_FILE):
        os.remove(TEST_SQLITE_FILE)


@pytest.fixture(scope="module")
def client(setup_database):
    # sobrescribir dependencias para usar la BD de pruebas y evitar autenticación
    security_module.hash_password = lambda pw: f"stub-{pw}"
    security_module.verify_password = lambda plain, hashed: True
    app.dependency_overrides[original_session.get_db] = override_get_db
    app.dependency_overrides[security_module.get_current_user] = lambda: override_get_current_user()
   
    try:
        from app.api.routes import auth as auth_module
        auth_module.hash_password = lambda pw: f"stub-{pw}"
        auth_module.verify_password = lambda plain, hashed: True
        auth_module.create_access_token = lambda data, expires_delta=None: "test-token"
    except Exception:
        pass
        
    with TestClient(app) as c:
        yield c
