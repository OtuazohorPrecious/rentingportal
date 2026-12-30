import pytest
from fastapi.testclient import TestClient

from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Listing

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_database():
    assert engine.url.database == "rentingportal_test", (
        "Refusing to wipe a real database"
    )
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


def add_home(**changes):
    home = {
        "area": "Yaba",
        "landmark": "near the market",
        "bedrooms": 2,
        "rent_per_year": 1_900_000,
        "other_fees": 0,
        "description": "Test home",
        "landlord_name": "Mrs. Bola",
        "status": "live",
    }
    with SessionLocal() as db:
        db.add(Listing(**(home | changes)))
        db.commit()


def test_search_respects_max_rent():
    add_home(rent_per_year=1_900_000)
    add_home(rent_per_year=2_500_000)
    homes = client.get("/listings", params={"max_rent": 2_000_000}).json()
    assert [home["rent_per_year"] for home in homes] == [1_900_000]


def test_pending_homes_are_hidden():
    add_home(status="pending")
    assert client.get("/listings").json() == []


def test_new_homes_start_as_pending():
    response = client.post(
        "/listings",
        json={
            "area": "Ikeja",
            "landmark": "near the mall",
            "bedrooms": 2,
            "rent_per_year": 3_000_000,
            "description": "Test",
            "landlord_name": "Mr. Ade",
        },
    )
    assert response.status_code == 201
    assert response.json()["status"] == "pending"


def test_pending_home_cannot_be_opened():
    add_home(status="pending")
    response = client.get("/listings/1")
    assert response.status_code == 404


def test_live_home_can_be_opened():
    add_home(status="live")
    response = client.get("/listings/1")
    assert response.status_code == 200
