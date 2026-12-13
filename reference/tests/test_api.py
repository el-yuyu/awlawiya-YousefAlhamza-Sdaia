import pytest
from fastapi.testclient import TestClient

from app.main import create_app

NORMAL = {"hours_open": 2, "followups": 0, "service_interrupted": False}


def test_valid_request():
    with TestClient(create_app()) as client:
        response = client.post("/v1/predict", json=NORMAL)
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"priority", "score", "model_version"}
    assert body["priority"] == "normal"
    assert 0 <= body["score"] <= 1
    assert body["model_version"] == "synthetic-lr-v1"


@pytest.mark.parametrize(
    "bad",
    [
        {},
        {**NORMAL, "hours_open": -1},
        {**NORMAL, "followups": "0"},
        {**NORMAL, "service_interrupted": 1},
        {**NORMAL, "extra": 1},
    ],
)
def test_invalid_request(bad):
    with TestClient(create_app()) as client:
        assert client.post("/v1/predict", json=bad).status_code == 422
