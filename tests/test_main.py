import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_get_client():
    payload = {"full_name":"Test User","email":"test@example.com","phone":"123","address":"Addr"}
    r = client.post("/clients/", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["email"] == "test@example.com"
    client_id = data["id"]
    r2 = client.get(f"/clients/{client_id}")
    assert r2.status_code == 200
    assert r2.json()["id"] == client_id

def test_list_clients():
    r = client.get("/clients/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_update_client():
    payload = {"full_name":"Up User","email":"up@example.com"}
    r = client.post("/clients/", json=payload)
    cid = r.json()["id"]
    upd = {"full_name":"Updated", "phone":"999"}
    r2 = client.put(f"/clients/{cid}", json=upd)
    assert r2.status_code == 200
    assert r2.json()["full_name"] == "Updated"

def test_delete_client():
    payload = {"full_name":"Del User","email":"del@example.com"}
    r = client.post("/clients/", json=payload)
    cid = r.json()["id"]
    r2 = client.delete(f"/clients/{cid}")
    assert r2.status_code == 204
    r3 = client.get(f"/clients/{cid}")
    assert r3.status_code == 404
