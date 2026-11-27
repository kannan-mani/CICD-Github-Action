
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app, get_db
from models import Base

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


def setup_database():
    Base.metadata.create_all(bind=engine)


def teardown_database():
    Base.metadata.drop_all(bind=engine)


def test_get_notes_ok():
    setup_database()

    try:
        with TestClient(app) as client:

            # Test GET endpoint
            response = client.get("/notes")
            assert response.status_code == 200

    finally:
        teardown_database()

def test_get_note_ok():
    setup_database()

    try:
        with TestClient(app) as client:

            # Test GET endpoint
            response = client.get("/note")
            assert response.status_code == 200

    finally:
        teardown_database()

def test_post_notes_ok():
    setup_database()

    try:
        with TestClient(app) as client:

            # Test POST endpoint
            response = client.post("/notes", json={"title": "Test Note"})
            assert response.status_code == 201
            assert response.json()["title"] == "Test Note"

    finally:
        teardown_database()

def test_post_note_ok():
    setup_database()

    try:
        with TestClient(app) as client:

            # Test POST endpoint
            response = client.post("/notes", json={"title": "Test Note"})
            assert response.status_code == 200
            assert response.json()["title"] == "Test Note"

    finally:
        teardown_database()