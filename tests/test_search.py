from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_search_endpoint_default():
    response = client.get("/search/search", params={"query": "test"})
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "test"
    assert data["top_k"] == 5
    assert isinstance(data["results"], list)

def test_search_endpoint_custom_top_k():
    response = client.get("/search/search", params={"query": "example", "top_k": 3})
    assert response.status_code == 200
    data = response.json()
    assert data["top_k"] == 3
    assert isinstance(data["results"], list)
