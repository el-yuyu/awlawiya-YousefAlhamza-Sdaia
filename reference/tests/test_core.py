from dataclasses import dataclass

from app.domain import Ticket, predict


@dataclass
class DummyModel:
    value: float
    version: str = "unit-double"

    def score(self, ticket: Ticket) -> float:
        return self.value


def test_threshold_boundary():
    ticket = Ticket(1, 0, False)
    assert predict(ticket, DummyModel(0.499)).priority == "normal"
    assert predict(ticket, DummyModel(0.5)).priority == "high"
