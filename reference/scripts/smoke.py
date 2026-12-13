"""Run a real HTTP readiness or acceptance check with Python's standard library."""

import argparse
import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def fetch(base, path, data=None):
    encoded = None if data is None else json.dumps(data).encode()
    req = Request(
        base.rstrip("/") + path, data=encoded, headers={"Content-Type": "application/json"}
    )
    try:
        with urlopen(req, timeout=2) as response:
            return response.status, json.load(response)
    except HTTPError as exc:
        with exc:
            return exc.code, json.load(exc)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base", default="http://127.0.0.1:8000", nargs="?")
    parser.add_argument("--ready-only", action="store_true")
    cli = parser.parse_args()
    status, ready = fetch(cli.base, "/ready")
    require(status == 200 and ready.get("status") == "ready", f"Readiness failed: {status}")
    if cli.ready_only:
        return
    status, _ = fetch(cli.base, "/health")
    require(status == 200, f"Health failed: {status}")
    for ticket, expected in [
        ({"hours_open": 2, "followups": 0, "service_interrupted": False}, "normal"),
        ({"hours_open": 60, "followups": 7, "service_interrupted": True}, "high"),
    ]:
        status, result = fetch(cli.base, "/v1/predict", ticket)
        require(
            status == 200 and result.get("priority") == expected, f"Prediction failed: {status}"
        )
        require(0 <= result["score"] <= 1, "Score out of range")
        require(result["model_version"] == ready["model_version"], "Model versions disagree")
        print(f"PASS prediction={expected} model={result['model_version']}")
    status, _ = fetch(cli.base, "/v1/predict", {})
    require(status == 422, f"Validation failed: {status}")
    print("PASS invalid request=422")


if __name__ == "__main__":
    main()
