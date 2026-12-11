from fastapi.testclient import TestClient
from app.main import create_app


def test_get_tasks():
    """Проверка получения списка задач."""

    app = create_app()

    with TestClient(app) as client:
        response = client.get("/api/tasks")

    assert response.status_code == 200
    assert response.json() == []
