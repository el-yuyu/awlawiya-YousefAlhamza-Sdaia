# Architecture (Awlawiya ticket priority API)

This file explains how a request moves through the service, how the service is built and released, and where the source and the generated files are.

## 1. Request flow (runtime)

```mermaid
flowchart LR
  C[Client] -->|POST /v1/predict| M[app/main.py<br>FastAPI + TicketRequest]
  M -->|valid ticket| D[app/domain.py<br>predict + rule]
  D -->|asks for a score| A[app/model_adapter.py<br>LinearModel]
  A -->|reads| J[model/priority.json]
  S[app/settings.py<br>MODEL_PATH] -.->|path| A
  D -->|score >= 0.5 = high, else normal| M
  M -->|priority, score, model_version| C
```

Step by step:

1. `main.py` checks the JSON body with `TicketRequest`: `hours_open` is a number from 0 to 720, `followups` is a whole number from 0 to 30, `service_interrupted` is true or false, and no extra fields are allowed. A bad body gets HTTP 422 and the model is never called.
2. `domain.py` holds the decision rule: a score of 0.5 or more is `high`, anything lower is `normal`. It does not know about HTTP or files, so a test can give it a fake model.
3. `model_adapter.py` loads `model/priority.json` (version `synthetic-lr-v1`) and calculates the score.
4. `settings.py` reads `MODEL_PATH` and falls back to `model/priority.json`. Only this setting changes if the model file moves.

If the model cannot be loaded at startup (file missing, not JSON, wrong shape), the app still starts: `/health` returns 200, but `/ready` and `/v1/predict` return 503. The service never invents a prediction.

## 2. The two ports

- Inside the container the app listens on port 8000.
- Outside, Docker Compose publishes it as `127.0.0.1:8081` (`"127.0.0.1:${API_PORT:-8081}:8000"` in `compose.yaml`). Only my own computer can open it.
- `.env.example` documents `API_PORT=8081` and `MODEL_PATH`. It is documentation; the real mapping is in `compose.yaml`.
- The test service `smoke` runs inside the Compose network and calls `http://api:8000`, the inside address.
- The `api` healthcheck calls `/ready` every 2 seconds, so the smoke test only starts after the model is loaded.

```mermaid
flowchart LR
  B[My computer<br>127.0.0.1:8081] -->|published port| P[api container<br>port 8000]
  K[smoke container] -->|http://api:8000| P
```

## 3. Where the source is

- The single source of truth is one notebook: `notebooks/Awlawiya.ipynb` (my working copy in Colab/Drive is `Awlawiya_YousefAlhamza.ipynb`).
- Every cell that starts with `# project-file` writes one project file (app code, tests, Dockerfile, compose, README-style files such as `REVIEW.md`).
- The `# workshop-state` cell sets `STAGE` (1, 2 or 3), which tells GitHub Actions how many checks to run.
- Project files are not copied by hand into the repository. The only hand edit outside the notebook is `.github/workflows/workshop.yml`, where I added the `Compile Python source` step on my branch.

## 4. Build and release path

```mermaid
flowchart LR
  N[Colab notebook] -->|File > Save a copy in GitHub| G[commit on workshop/yousef]
  G --> V[Actions: Verify workshop]
  V --> R[Pull request + human review]
  R -->|merge| MAIN[main + green run]
  MAIN -->|GitHub Release v1.0.0| T[tag run]
  T --> PUB[Publish the checked image to GHCR]
  PUB --> ST[Run published image in temporary staging by digest]
  V --> ART[artifact awlawiya-stage-3]
```

What each part does:

1. Edit in Colab, then `File > Save a copy in GitHub` creates a commit on `workshop/yousef` (not on the instructor's branch).
2. The `Verify workshop` job rebuilds the project from the notebook (`Materialize project`), compiles it (`Compile Python source`), installs and runs the tests (`Install and test`), then runs the quality gates (`Review quality gates`: Ruff check, Ruff format check, mypy, and the review decision in `REVIEW.md`). After that it runs the real Docker Compose test (`Run Compose acceptance`) and checks the port and the image title (`Verify the Day 2 port and image label`).
3. The change goes into `main` only through a pull request that a human reviewed. The gate needs the exact line `Reviewer decision: accept` in `REVIEW.md`, which I only write after the review really happened.
4. After merge I wait for the green run on the exact commit on `main`, then create a GitHub Release with the tag `v1.0.0`.
5. The tag run checks the commit again, publishes the checked image to GitHub Container Registry (GHCR) and then pulls that same image by its `@sha256:...` digest in a fresh job and runs the HTTP check. This staging is temporary, inside Actions, and ends after the test. It is not a production service.

## 5. Where the generated files are

- The run of Actions saves a clean copy of the generated project as the artifact `awlawiya-stage-3` (open the run, then Artifacts). I keep the artifact of the successful run.
- The image is identified by its digest (`@sha256:...`), not by the commit ID and not by the ZIP checksum of the artifact.

## 6. One engineering decision and one limit

- Decision: the rule (`domain.py`) is separate from the model (`model_adapter.py`) and from HTTP (`main.py`). Because of this, a tiny fake model can test the 0.5 boundary directly. When I changed `>= 0.5` to `> 0.5` on purpose, `test_threshold_boundary` failed in Actions and showed the break.
- Limit before production: the model is trained on synthetic teaching data (400 rows, seed 204), so its score is not proof of real-world accuracy. The tests prove the API contract and the behavior, not fairness, accuracy on real tickets, security, load or monitoring.
