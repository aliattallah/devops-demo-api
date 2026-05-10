from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_item():
    response = client.post("/items?name=apple")
    assert response.status_code == 200
    assert response.json()["message"] == "Item 'apple' added"


def test_get_items():
    response = client.get("/items")
    assert response.status_code == 200
    assert "items" in response.json()


def test_delete_item():
    client.post("/items?name=banana")
    response = client.delete("/items/banana")
    assert response.status_code == 200
    assert response.json()["message"] == "Item 'banana' removed"