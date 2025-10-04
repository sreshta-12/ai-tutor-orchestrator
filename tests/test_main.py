import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_orchestrate_notes_flow():
    payload = {
        "user_info": {"user_id":"t1","mastery_level_summary":"beginner","grade_level":"undergrad"},
        "chat_history": [{"role":"user","content":"Please make notes on IP routing"}],
        "message": "Notes on IP routing"
    }
    r = client.post("/orchestrate", json=payload)
    assert r.status_code == 200
    j = r.json()
    assert j["status"] in ("success","needs_more_info")
