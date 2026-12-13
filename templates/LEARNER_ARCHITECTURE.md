# Architecture | Awlawiya

> Copy this as `ARCHITECTURE.md` in your repo. Adjust labels and descriptions to match your own project. Keep the generated artifact separate from the notebook sources.

## Repository source of truth

```text
your-repo/
├── README.md
├── ARCHITECTURE.md
├── notebooks/Awlawiya.ipynb
├── tools/materialize.py
└── .github/workflows/workshop.yml
```

## Generated Stage 3 artifact

```text
awlawiya-stage-3/
├── app/                  # API, domain rule, model adapter, settings
├── model/priority.json   # Synthetic model parameters and version
├── tests/                # Unit, HTTP integration, and model behavior
├── scripts/smoke.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── compose.yaml
├── pyproject.toml
└── REVIEW.md
```

## Request flow

```mermaid
flowchart LR
  Client["Client"] --> API["FastAPI: validate input"]
  API --> UseCase["Prediction use case: label rule"]
  UseCase --> Model["Model adapter: score"]
  Config["Settings: MODEL_PATH"] --> Model
  Weights["JSON model and version"] --> Model
  UseCase --> API
  API --> Response["Priority, score, model version"]
```

## Delivery flow

```text
Colab GitHub save → workshop branch commit → Actions verification → artifact
            → reviewed PR to own main → new release tag → GHCR image digest
            → fresh staging job pulls that digest and checks HTTP
```

## Explain your decisions

- **Separation:** [Explain why a prediction unit test does not need FastAPI or Docker.]
- **Failure behavior:** [Explain the difference between alive and ready when a model file is missing.]
- **Reproducibility:** [Explain how the source commit, artifact, model version, and image digest let a reviewer trace the result.]
- **Limit:** [Explain what your synthetic examples do not prove about a real deployment.]
