import sys
sys.path.insert(0, "/app")

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_search_laptop():
    response = client.get("/products/search?q=laptop")
    assert response.status_code == 200
    assert any(p["name"] == "Laptop" for p in response.json())

def test_search_case_insensitive():
    response = client.get("/products/search?q=MOBILE")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_search_no_results():
    response = client.get("/products/search?q=xyz123")
    assert response.status_code == 200
    assert response.json() == []