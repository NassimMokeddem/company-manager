
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


@pytest.fixture
def auth_client(client):
    # Chaque utilisateur possède son propre TestClient
    with TestClient(app) as test_client:
        register_response = test_client.post(
            "/auth/register",
            json={
                "email": "test@example.com",
                "password": "TestPassword123!",
            },
        )
        assert register_response.status_code == 201

        login_response = test_client.post(
            "/auth/login",
            data={
                "username": "test@example.com",
                "password": "TestPassword123!",
            },
        )
        assert login_response.status_code == 200

        token = login_response.json()["access_token"]

        test_client.headers.update({
            "Authorization": f"Bearer {token}"
        })

        yield test_client


@pytest.fixture
def admin_client(client):
    with TestClient(app) as test_client:
        # Créer le compte administrateur
        register_response = test_client.post(
            "/auth/register",
            json={
                "email": "admin@example.com",
                "password": "AdminPassword123!",
            },
        )
        assert register_response.status_code == 201

        # Modifier son rôle dans la base de test
        from app.models.user import User

        db_generator = app.dependency_overrides[get_db]()
        db = next(db_generator)

        try:
            admin = db.query(User).filter(
                User.email == "admin@example.com"
            ).first()

            admin.role = "admin"
            db.commit()
        finally:
            try:
                next(db_generator)
            except StopIteration:
                pass

        # Connexion administrateur
        login_response = test_client.post(
            "/auth/login",
            data={
                "username": "admin@example.com",
                "password": "AdminPassword123!",
            },
        )
        assert login_response.status_code == 200

        token = login_response.json()["access_token"]

        test_client.headers.update({
            "Authorization": f"Bearer {token}"
        })

        yield test_client
