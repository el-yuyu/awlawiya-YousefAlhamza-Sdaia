"""Instructor reproducibility utility. Requires scikit-learn, not used in serving."""

import json
import random
from pathlib import Path

from sklearn.linear_model import LogisticRegression  # type: ignore[import-untyped]

rng = random.Random(204)
features = ["hours_open", "followups", "service_interrupted"]
rows = [(rng.randint(0, 72), rng.randint(0, 8), rng.randint(0, 1)) for _ in range(400)]
labels = [int(h / 24 + f / 3 + 2 * i >= 3) for h, f, i in rows]
model = LogisticRegression(max_iter=300, solver="liblinear", random_state=204).fit(rows, labels)
output = {
    "version": "synthetic-lr-v1",
    "features": features,
    "intercept": round(float(model.intercept_[0]), 8),
    "weights": [round(float(value), 8) for value in model.coef_[0]],
    "provenance": {"seed": 204, "rows": 400, "kind": "synthetic teaching data"},
}
target = Path(__file__).resolve().parents[1] / "model" / "priority.json"
target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
