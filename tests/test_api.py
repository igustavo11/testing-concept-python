import pytest
from fastapi.testclient import TestClient

from app.main import app, service

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_database():
    service.db.clear()
    yield
    service.db.clear()


def test_create_item_api():
    response = client.post("/items/", json={"name": "Teclado Mecânico", "price": 250.0})
    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "Teclado Mecânico"
    assert data["price"] == 250.0
    assert "id" in data


def test_list_items_api():
    client.post("/items/", json={"name": "Monitor", "price": 1000.0})
    response = client.get("/items/")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Monitor"
    assert data[0]["price"] == 1000.0


def test_list_empty_items():
    response = client.get("/items/")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == 0


def test_update_item_api():
    create_response = client.post("/items/", json={"name": "Mouse", "price": 50.0})
    assert create_response.status_code == 201
    item_id = create_response.json()["id"]
    update_response = client.put(
        f"/items/{item_id}", json={"name": "Mouse Gamer", "price": 75.0}
    )
    assert update_response.status_code == 200

    data = update_response.json()
    assert data["name"] == "Mouse Gamer"
    assert data["price"] == 75.0
    assert data["id"] == item_id


def test_update_nonexistent_item():
    fake_id = "550e8400-e29b-41d4-a716-446655440000"
    response = client.put(
        f"/items/{fake_id}", json={"name": "Item Inexistente", "price": 100.0}
    )
    assert response.status_code == 404


def test_delete_item_api():
    create_response = client.post("/items/", json={"name": "Headset", "price": 200.0})
    assert create_response.status_code == 201
    item_id = create_response.json()["id"]
    get_before = client.get("/items/")
    assert len(get_before.json()) == 1
    delete_response = client.delete(f"/items/{item_id}")
    assert delete_response.status_code == 200
    get_after = client.get("/items/")
    assert len(get_after.json()) == 0


def test_delete_nonexistent_item():
    fake_id = "550e8400-e29b-41d4-a716-446655440000"
    response = client.delete(f"/items/{fake_id}")
    assert response.status_code == 404
