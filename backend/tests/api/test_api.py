from fastapi.testclient import TestClient

from sdc.api.main import app

client = TestClient(app)


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_list_breaks_returns_samples() -> None:
    resp = client.get("/api/breaks")
    assert resp.status_code == 200
    assert any(b["break_id"] == "BRK-0001" for b in resp.json())


def test_unknown_break_is_404() -> None:
    assert client.get("/api/breaks/NOPE").status_code == 404


def test_triage_then_approve_flow() -> None:
    run = client.post("/api/breaks/BRK-0001/triage").json()
    assert run["status"] == "awaiting_approval"

    resp = client.post(
        "/api/breaks/BRK-0001/approval",
        json={"decision": "approve", "reviewer": "analyst-1"},
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "done"
    assert client.get("/api/breaks/BRK-0001").json()["status"] == "approved"


def test_approving_escalated_break_conflicts() -> None:
    run = client.post("/api/breaks/BRK-0003/triage").json()
    assert run["status"] == "escalated"
    resp = client.post(
        "/api/breaks/BRK-0003/approval",
        json={"decision": "approve", "reviewer": "analyst-1"},
    )
    assert resp.status_code == 409
