# Awlawiya | [Your project name]

> Copy the body below into the README of **your** repository. Replace every bracketed example with your own details. Do not copy a sample result as if you observed it.

## What this service does

[Describe the synthetic support-ticket problem. State the inputs and the `normal`/`high` output. Explain that it does not act on real tickets.]

## How to reproduce

1. Open [your notebook after merge](PASTE_NOTEBOOK_LINK) to see the three checkpoints.
2. Open the [green Stage 3 Actions run](PASTE_RUN_LINK) and download/extract `awlawiya-stage-3`.
3. From the extracted artifact directory, with Docker Compose available, run:

```sh
docker compose up --build --wait api
docker compose run --rm --no-deps smoke
docker compose down -v
```

If you do not have Docker locally, use the linked hosted run as your execution record.

## API contract

| Method and route | Meaning |
|---|---|
| `GET /health` | The API process is running. |
| `GET /ready` | The model is loaded; otherwise returns `503`. |
| `POST /v1/predict` | Validate and score a ticket. Invalid input returns `422`. |

Example request: `{"hours_open":2,"followups":0,"service_interrupted":false}`

Observed result: [paste your status, prediction and model version here; describe where you observed them.]

## Architecture and evidence

See [ARCHITECTURE.md](ARCHITECTURE.md). Add your reviewed PR, red regression run, repaired run, Compose verification run (Day 2 or Stage 3), tagged release, staging run, and exact image digest. In the Compose run, point to the HTTP smoke result, live host port, and image title. Identify the final commit SHA. [Write one design decision and one limitation. For example, fixed test examples do not measure model performance on unseen requests.]
