# Reference results

## Observed locally

| Check | Result |
|---|---|
| Day 1 starter | 7 tests passed before adding your own validation case. |
| Day 1 request example | 200; `priority: normal`, `score: 0.004084`, `model_version: synthetic-lr-v1`. |
| Day 1 contract errors | Wrong follow-up type → 422. Missing model → ready 503 while health remains 200. |
| Days 2 and 3 starter | 12 tests passed; adds deterministic behavior, readiness and degraded service checks. |
| Real HTTP on local Uvicorn | Normal and high both passed with the correct model version; missing fields returned 422. This is not a Docker or hosted staging result. |
| Day 3 review tools | Ruff checks and formatting passed; mypy reported no errors across 5 app source files. |
| Controlled failure and repair | Replacing `>= 0.5` with `> 0.5` caused one threshold test to fail. Restoring it returned to 12 passes. |
| Slide-to-lab targets | 60 links checked against the cell IDs in the notebook file. |

The unchanged starter can pass the setup check. For Day 1, compare the learner’s new invalid-input case as well as the green run. Adding one case to the 7-test starter yields 8; other additions can change the total.

## Observed in hosted GitHub Actions

| Check | Evidence |
|---|---|
| Day 1 starter, corrected notebook revision | [Green workshop checks on the pinned starter](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/47805642900) |
| Day 1 with one additional invalid-input case | [Hosted rehearsal](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/48108879946): 8 tests passed; this was not a learner OAuth/save test. |
| Day 2 tests and real Compose HTTP acceptance | [Hosted Day 2 checkpoint](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/47804727213) |
| Day 3 verification with review-note fixture and Compose | [Hosted Day 3 checkpoint](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/47804723419) |
| Intentional threshold failure | [Expected red QA run](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/47804768805). The green Day 3 checkpoint uses the correct operator. |

These are training-repository checks. The GitHub Actions artifact ZIP digest identifies the ZIP only; it is not a GHCR image digest or proof of staging. The hosted test runs are not peer review or learner submissions.

## Latest workshop rehearsal

- [Stage 3 from the updated materials](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/48111413228): 13 tests (one additional Day 1 case), a successful added compile step, Ruff and mypy green, real HTTP smoke passing, host address `127.0.0.1:8081`, and an observed OCI title. The review note is an instructor QA fixture.
- [Incomplete Stage 2](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/48111405690): Python and internal HTTP smoke passed, but the new gate correctly rejected the unchanged host port. The core path requires the existing Day 2 edits.

- [Instructor registry rehearsal](https://github.com/almiyead-rgb/awlawiya-ai-software-workshop/actions/runs/48111742058): a separate test package was published using the built-in Actions token. A fresh job pulled the same SHA-256 image digest from GHCR and confirmed readiness, both predictions and HTTP 422. This rehearses the registry and staging mechanics; it uses an instructor QA branch and separate package, not a student Git tag or submission.

## Not yet verified in a learner account

- The native GitHub save was not rehearsed with a learner's own repository and permissions.
- A learner still needs to verify that a release tag in their own repository triggers publication and staging, and that their account permits package access. The separate instructor registry rehearsal does not prove that path.
- Before sharing submission links, confirm reviewer access for the repo and private image.
