import pytest
from fastapi.testclient import TestClient

from app.domain import Ticket, predict
from app.main import create_app
from app.model_adapter import load_model
from app.settings import DEFAULT_MODEL, Settings

HIGH = {"hours_open": 60, "followups": 7, "service_interrupted": True}


def test_model_behavior():
    model = load_model(DEFAULT_MODEL)
    normal = predict(Ticket(2, 0, False), model)
    high = predict(Ticket(60, 7, True), model)
    assert normal.priority == "normal"
    assert high.priority == "high"
    assert 0 <= normal.score < high.score <= 1
    assert high == predict(Ticket(60, 7, True), model)


@pytest.mark.parametrize("contents", [None, "not JSON", "[]"])
def test_degraded_app(tmp_path, contents):
    path = tmp_path / "priority.json"
    if contents is not None:
        path.write_text(contents, encoding="utf-8")
    with TestClient(create_app(Settings(path))) as client:
        assert client.get("/health").status_code == 200
        assert client.get("/ready").status_code == 503
        assert client.post("/v1/predict", json=HIGH).status_code == 503


def test_ready_reports_model_version():
    with TestClient(create_app()) as client:
        assert client.get("/ready").json() == {
            "status": "ready",
            "model_version": "synthetic-lr-v1",
        }
