import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from app.domain import Ticket, predict
from app.model_adapter import LinearModel, load_model
from app.settings import Settings

LOGGER = logging.getLogger(__name__)


class TicketRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    hours_open: float = Field(ge=0, le=720, allow_inf_nan=False)
    followups: int = Field(ge=0, le=30)
    service_interrupted: bool


class PredictionResponse(BaseModel):
    priority: Literal["normal", "high"]
    score: float = Field(ge=0, le=1)
    model_version: str


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings or Settings.from_environment()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.model = None
        try:
            app.state.model = load_model(config.model_path)
        except (OSError, ValueError):
            LOGGER.warning("Model did not load; prediction is unavailable.")
        yield
        app.state.model = None

    api = FastAPI(title="Awlawiya", version="1.0.0", lifespan=lifespan)

    def model_for(request: Request) -> LinearModel:
        model: LinearModel | None = getattr(request.app.state, "model", None)
        if model is None:
            raise HTTPException(status_code=503, detail="Model not ready")
        return model

    @api.get("/health")
    def health() -> dict[str, str]:
        return {"status": "alive"}

    @api.get("/ready", responses={503: {"description": "Model not ready"}})
    def ready(request: Request) -> dict[str, str]:
        return {"status": "ready", "model_version": model_for(request).version}

    @api.post(
        "/v1/predict",
        response_model=PredictionResponse,
        responses={503: {"description": "Model not ready"}},
    )
    def prediction(data: TicketRequest, request: Request) -> PredictionResponse:
        result = predict(Ticket(**data.model_dump()), model_for(request))
        return PredictionResponse(
            priority=result.priority, score=result.score, model_version=result.model_version
        )

    return api


app = create_app()
