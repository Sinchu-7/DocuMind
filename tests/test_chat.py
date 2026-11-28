from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_chat_endpoint():
    # Simple query test; the placeholder LLM just echoes the prompt
    response = client.post("/chat/chat", json={"query": "Hello"})
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "sources" in data
    # Since LLM is placeholder, answer should contain the prompt
    assert "Hello" in data["answer"]
