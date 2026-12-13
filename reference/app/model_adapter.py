import json
import math
from dataclasses import dataclass
from pathlib import Path

from app.domain import Ticket


@dataclass(frozen=True)
class LinearModel:
    intercept: float
    hours_weight: float
    followups_weight: float
    interruption_weight: float
    version: str

    def score(self, ticket: Ticket) -> float:
        logit = (
            self.intercept
            + self.hours_weight * ticket.hours_open
            + self.followups_weight * ticket.followups
            + self.interruption_weight * ticket.service_interrupted
        )
        bounded = min(60.0, max(-60.0, logit))
        return 1.0 / (1.0 + math.exp(-bounded))


def load_model(path: Path) -> LinearModel:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("features") != [
        "hours_open",
        "followups",
        "service_interrupted",
    ]:
        raise ValueError("Unexpected model features")
    version = data.get("version")
    if not isinstance(version, str) or not version.strip():
        raise ValueError("Model version is required")
    weights = data.get("weights")
    if not isinstance(weights, list) or len(weights) != 3:
        raise ValueError("Expected three weights")
    numbers = [data.get("intercept"), *weights]
    if not all(type(n) in (int, float) and abs(n) <= 1000 and math.isfinite(n) for n in numbers):
        raise ValueError("Model parameters must be finite and bounded")
    intercept, hours, followups, interruption = (float(n) for n in numbers)
    return LinearModel(intercept, hours, followups, interruption, version)
