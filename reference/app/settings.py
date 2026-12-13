import os
from dataclasses import dataclass
from pathlib import Path

DEFAULT_MODEL = Path(__file__).resolve().parents[1] / "model" / "priority.json"


@dataclass(frozen=True)
class Settings:
    model_path: Path

    @classmethod
    def from_environment(cls) -> "Settings":
        return cls(Path(os.environ.get("MODEL_PATH") or DEFAULT_MODEL))
