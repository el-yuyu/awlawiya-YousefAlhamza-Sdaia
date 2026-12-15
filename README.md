# Awlawiya

Awlawiya is a small API that suggests a priority for a support ticket. The answer is `normal` or `high`.

The data is fake (synthetic) and the model is already trained, so I did not train anything. The API only suggests a priority. It does not change, assign or close tickets.

## What goes in and what comes out

A ticket has 3 inputs:

- `hours_open`: a number from 0 to 720
- `followups`: a whole number from 0 to 30
- `service_interrupted`: true or false

The API gives back 3 things:

- `priority`: normal or high
- `score`: a number between 0 and 1
- `model_version`: the version of the model file

The rule is simple: if the score is 0.5 or more, the priority is `high`. If not, it is `normal`.

## Example

Request:

```json
{"hours_open": 2, "followups": 0, "service_interrupted": false}
```

Result (status 200):

```json
{"priority": "normal", "score": 0.004084, "model_version": "synthetic-lr-v1"}
```

A bad request, for example `"followups": 0.5` or an extra field, gets status 422.

## The routes

- `POST /v1/predict` gives the priority for a ticket.
- `GET /health` checks that the app is on. It is always 200.
- `GET /ready` checks that the model is loaded. It is 200 if yes and 503 if no.
- `GET /openapi.json` describes the API.

## How the project is built

- All the project code lives in one notebook: `notebooks/Awlawiya.ipynb` (a Colab notebook). GitHub Actions rebuilds the project from it and checks it.
- How a request moves, the two ports, and the build and release path are in [ARCHITECTURE.md](ARCHITECTURE.md).

## Repository structure

This is what is inside the repository. The files marked workshop template came with the template and I did not write them. My work is the notebook, this README and ARCHITECTURE.md.

```
awlawiya-YousefAlhamza-Sdaia/
├── notebooks/
│   └── Awlawiya.ipynb        # my project: all the code and notes are here
├── .github/
│   └── workflows/
│       └── workshop.yml      # GitHub Actions: tests, Docker Compose, release
├── README.md                 # this file
├── ARCHITECTURE.md           # request flow, ports, build and release path
├── .gitignore                # ignore list
├── docs/                     # workshop template: slides and pages
├── reference/                # workshop template: reference copy of the project
├── sync/                     # workshop template: Code.gs
├── templates/                # workshop template: README and architecture templates
├── tools/                    # workshop template: scripts that build and check the course files
├── COURSE_PLAN.md            # workshop template
├── GLOSSARY.md               # workshop template
├── INSTRUCTOR.md             # workshop template
├── RUBRIC.md                 # workshop template
├── RUN_RESULTS.md            # workshop template
├── STUDENT_GUIDE.md          # workshop template
├── SUBMISSION.md             # workshop template
├── SYNC.md                   # workshop template
├── TROUBLESHOOTING.md        # workshop template
└── VIDEOS.md                 # workshop template
```

The project files (the app, the model, the tests, Docker and so on) are not saved one by one in the repo. They are cells inside the notebook. Every time GitHub Actions runs, it writes them out and checks them. This is what gets written (in Colab the folder is `awlawiya-project/`, in Actions it is `build/`, and the run saves it in the artifact `awlawiya-stage-3`):

```
awlawiya-project/
├── app/
│   ├── __init__.py
│   ├── main.py             # routes and input checks (TicketRequest)
│   ├── domain.py           # the 0.5 rule
│   ├── model_adapter.py    # loads the model and calculates the score
│   └── settings.py         # the MODEL_PATH setting
├── model/
│   └── priority.json       # the model file (trained on synthetic data)
├── tests/
│   ├── test_core.py        # the 0.5 boundary test
│   ├── test_api.py         # a valid request and the 422 cases
│   └── test_behavior.py    # model behavior and the 503 cases
├── scripts/
│   └── smoke.py            # HTTP check that Docker Compose runs
├── Dockerfile              # the image (non-root user, image title)
├── compose.yaml            # port 127.0.0.1:8081 outside, 8000 inside
├── .env.example            # API_PORT and MODEL_PATH (documentation)
├── .dockerignore
├── pyproject.toml          # Ruff and mypy settings
├── requirements.txt
├── requirements-dev.txt    # tools for the tests and checks
└── REVIEW.md               # the review record
```

## What I did in Day 1

**D1.A - The contract.** I looked at `TicketRequest` in `app/main.py`. It has 3 rules, one for each input. `followups` has to be a whole number, so a string like `"0"` and a number like `0.5` are both rejected with 422. `hours_open` can have decimals because hours can be part of an hour.

**D1.B - How a request moves.** A request goes through 3 files: `app/main.py` checks the data, `app/domain.py` decides normal or high using the 0.5 rule, and `app/model_adapter.py` calculates the score from the model file. `app/settings.py` picks the model file. To use a different model I only change `MODEL_PATH`. If the model file is missing, the app does not crash: `/health` still says 200, `/ready` says 503, and a valid prediction request also gives 503, so the API never makes up a priority.

**D1.C - Tests.** There were 7 tests at the start. I added one more bad ticket to `tests/test_api.py`: `followups = 0.5`. The API must reject it with 422 because a follow-up count has to be a whole number. Now there are 8 tests and all of them pass.

## What I did in Day 2

**D2.A - The Dockerfile.** The image runs as a normal user (`USER 10001:10001`), not as root. I added the image title `Awlawiya ticket priority API` with the label `org.opencontainers.image.title`.

**D2.B - Ports and the test service.** In `compose.yaml` the outside port is `127.0.0.1:8081` and the container port stays 8000. I also set `API_PORT=8081` in `.env.example` (that file is only documentation). The test service calls the inside address `http://api:8000` and only starts after `/ready` says 200.

**D2.C - Behavior tests and Docker.** I ran the behavior tests: a normal ticket gives normal, a busy ticket gives high, the same input gives the same answer, and a missing or broken model gives 503 on `/ready`. In Colab 13 tests pass. The real Docker check ran in GitHub Actions (see the Day 2 link below).

## What I did in Day 3

- I added the step `Compile Python source` to `.github/workflows/workshop.yml` on my own branch `workshop/yousef`, right before `Install and test`.
- I opened pull request #1 into `main`.
- On purpose I changed the rule from `>= 0.5` to `> 0.5`. The threshold test `test_threshold_boundary` failed in Actions (red run below). I did not change the test. Then I put `>= 0.5` back.
- A classmate (Khalid-iq) reviewed the pull request and asked me to add a "Limits" section to this README. I added it (see below), replied in the PR, and recorded the review in `REVIEW.md` (inside the notebook). After that the checks were green and I merged the pull request.
- I created the release `v1.0.0` on the merged commit on `main` (9efc79f). The tag run published the image to GitHub Container Registry, then pulled the same image by its digest and ran the HTTP check in temporary staging. It passed.

## Limits (what the tests do not prove)

- The model is trained on fake (synthetic) data, so the score does not show real-world accuracy.
- The tests only check how the API behaves: the inputs, the 422 and 503 answers, and the 0.5 rule. They do not prove that the priority is right or fair for real tickets.
- The tests do not cover security (there is no login or rate limit), many users at the same time, or monitoring.
- The staging run is temporary and only lives inside GitHub Actions. It is not a production service.

## How to run the tests again

- In Colab: open the notebook, run the setup cell, run the cells in order, and run the test cells. D1.C should say 8 passed and D2.C should say 13 passed.
- In GitHub: push the notebook to a branch (File > Save a copy in GitHub, path `notebooks/Awlawiya.ipynb`) or open the Actions tab and press Re-run all jobs.
- With Docker on my computer: download the artifact `awlawiya-stage-3` of a green run, unzip it and run:

```
docker compose up --build --wait api
docker compose run --rm --no-deps smoke
docker compose down -v
```

## Evidence

- Day 1, green run (commit 08fd6ff, 8 tests passed): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49149864780
- Day 2, green run with Docker Compose (commit 8710a4f; normal, high and 422 pass; port 127.0.0.1:8081; image title): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49247522196
- Day 3, intended red run (commit b45ce2f; `test_threshold_boundary` failed): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49365895693
- Day 3, run after restoring `>= 0.5` (commit e8482d9; tests pass, the review gate was still waiting for the review): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49366194888
- Day 3, green run after the review was accepted (commit af1542c; Ruff, mypy, pytest and Docker Compose pass; artifact awlawiya-stage-3 saved): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49373219499
- Pull request with the review comment: https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/pull/1
- Merge commit on main (9efc79f), green run: https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49373951674
- Release v1.0.0: https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/releases/tag/v1.0.0
- Tag run with Publish the checked image and Run published image in temporary staging (both passed; artifact awlawiya-stage-3): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49374322708
- Published image (GHCR): `ghcr.io/el-yuyu/awlawiya-yousefalhamza-sdaia@sha256:70026797fe6db8014de2036320758077a791fd6f353da9cbbed978be4310b575`
- Staging job (HTTP check passed for the same digest): https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/actions/runs/49374322708/job/151956256692
- Architecture: https://github.com/el-yuyu/awlawiya-YousefAlhamza-Sdaia/blob/main/ARCHITECTURE.md

## Training-program attribution

This project was completed for the Software Engineering Practices for AI Systems workshop (project Awlawiya), delivered by SDAIA Academy as a three-day program. Session: December 2026. Training-program reference: [SDAIA Academy on GitHub](https://github.com/SDAIAAcademy).
