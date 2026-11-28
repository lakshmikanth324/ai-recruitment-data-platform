from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_search():
    response = client.post(
        "/candidates/search",
        json={"query": "Python Spark data engineer", "limit": 3},
    )
    assert response.status_code == 200
    assert len(response.json()) <= 3
