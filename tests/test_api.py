from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_task_lifecycle():
    created = client.post("/tasks", json={"title": "Learn DevOps"})
    assert created.status_code == 201
    url = f"/tasks/{created.json()['id']}"

    assert client.get(url).json()["title"] == "Learn DevOps"
    assert created.json() in client.get("/tasks").json()

    updated = client.put(url, json={"title": "Learn DevOps", "done": True})
    assert updated.json()["done"] is True

    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_empty_title_is_rejected():
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422