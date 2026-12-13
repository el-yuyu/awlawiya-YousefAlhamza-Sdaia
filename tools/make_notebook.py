"""Build the instructor starter notebook from the reviewed source templates."""
import json
from pathlib import Path
from materialize import ALLOWED

ROOT = Path(__file__).resolve().parents[1]
cells = []


def add(identifier, kind, source, tag=None):
    metadata = {"id": identifier}
    if tag:
        metadata["tags"] = [tag]
    cell = dict(id=identifier, metadata=metadata, cell_type=kind, source=source.splitlines(True))
    if kind == "code":
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)


def md(i, s):
    add(i, "markdown", s)


def py(i, s):
    add(i, "code", s)


def files(day, paths):
    for name in paths:
        n = ALLOWED[day - 1].index(name) + 1
        source = (ROOT / "reference" / name).read_text()
        md(f"day{day}-f{n}", f"**Project file:** `{name}`  \nRead it, run its cell, then preserve the file marker and outer `write(...)` call when you make a change.")
        assert "'''" not in source
        add(f"day{day}-w{n}", "code", f"# project-file\nwrite({name!r}, r'''{source}''')", "project-file")


md("start", """# Awlawiya | AI Software Engineering Workshop
Build one small production-style model service in the same notebook across all three days.

**Start here:** obtain your own workshop repository using the instructor's link. Open the starter, then **File → Save a copy in Drive** once. Reopen that same Drive copy in every session. Never put account tokens, real tickets, or personal data in these cells.

**How the tools fit:** Colab runs Python and edits the project. GitHub Actions runs real Docker/Compose and verifies releases. Do not install Docker in hosted Colab. Use a free Google account and a free GitHub account. No API key, personal access token, GPU, billing setup, or paid subscription is required. GitHub permissions and account usage limits still apply.

**Work in order:** run Setup and the completed file cells through your current day; don't run ahead. After a runtime reset, rerun Setup and the completed sections. Your edits live in the notebook, not the disposable runtime.

**Save:** Ctrl+S saves to Drive. For the beginner route, use **File → Save a copy in GitHub** at each checkpoint, same branch `workshop/<your-id>`, same path `notebooks/Awlawiya.ipynb`. A successful GitHub save creates the commit and starts Actions. The first GitHub save may ask you to connect your account in the official Colab interface. Do not create, paste, or share a token. If OAuth is not allowed, download the .ipynb and upload it to the same branch and path in GitHub.
""")
add("workshop-state", "code", "# workshop-state\nSTAGE = 1", "workshop-state")
py("setup", """from pathlib import Path
import os
import subprocess
import sys

PROJECT = Path.cwd().resolve() / "awlawiya-project"
DEPS = Path.cwd().resolve() / "awlawiya-deps"
PROJECT.mkdir(exist_ok=True)
PYTHON = sys.executable
WORKSHOP_ENV = {**os.environ, "PYTHONPATH": str(DEPS), "PYTHONNOUSERSITE": "1"}

def write(name, content):
    target = (PROJECT / name).resolve()
    if PROJECT not in target.parents:
        raise ValueError("Project files must stay inside the workshop folder.")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print("Saved", name)

def run_command(*args, environment=WORKSHOP_ENV):
    result = subprocess.run([str(PYTHON), *args], cwd=PROJECT, env=environment,
                            capture_output=True, text=True)
    for output in (result.stdout, result.stderr):
        if output:
            print(output.rstrip())
    result.check_returncode()

def run(*args):
    run_command("-m", *args)

print("Environment ready. Start with D1.A.")
""")
md("d1a", """## D1.A · Define the API contract
A fictional support team needs a consistent priority suggestion. The service never changes real tickets. Use a synthetic ticket with `hours_open`, `followups`, and `service_interrupted`. A prediction returns `priority`, `score`, and `model_version`. The score is not calibrated confidence.

Locate the input limits in `TicketRequest`. Predict what happens when a string is submitted as `followups`. Write your prediction in a new Markdown cell, then confirm it in D1.C.
""")
files(1, ALLOWED[0][:1]+ALLOWED[0][4:5])
md("d1b", """## D1.B · Separate HTTP, scoring, and settings
Read the call chain: the API validates requests; the use case decides priority; the adapter reads a versioned JSON model; settings choose the model file. The model was fitted on synthetic examples; you do not train it in this workshop.

Trace one change: if the model path changes, identify the only setting you should change. In the demo below, run an alternate model path without editing a FastAPI route.
""")
files(1, ALLOWED[0][1:4]+ALLOWED[0][5:8])
md("d1c", """## D1.C · Test and commit the first working slice
Read the unit test and API tests. Add one negative input case to the parametrized test in `tests/test_api.py`, for example a fractional follow-up count, and confirm it is rejected. Keep the marked file cell; a separate scratch cell is not exported.

Use a clean environment. Your reference run before extensions is **7 tests passed**. The demo prints a successful normal prediction, a 422 response, and an isolated not-ready response. Leave `STAGE = 1` and commit to your workshop branch. Open the matching Actions run, not the one on main.
""")
files(1, ALLOWED[0][8:])
py("d1test", """run_command("-m", "pip", "install", "-q", "--disable-pip-version-check",
            "--upgrade", "--no-warn-conflicts", "--target", str(DEPS),
            "-r", "requirements-dev.txt", environment=os.environ)
run("pytest", "-q", "tests/test_core.py", "tests/test_api.py")
demo = r'''
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import create_app
from app.settings import Settings

ticket = {"hours_open": 2, "followups": 0, "service_interrupted": False}
with TestClient(create_app()) as c:
    valid = c.post("/v1/predict", json=ticket)
    bad = c.post("/v1/predict", json={**ticket, "followups": "0"})
    assert "post" in c.get("/openapi.json").json()["paths"]["/v1/predict"]
    print(valid.status_code, valid.json())
    print(bad.status_code, "invalid followups")
with TestClient(create_app(Settings(Path("model/unknown.json")))) as c:
    assert c.get("/health").status_code == 200
    assert c.get("/ready").status_code == 503
    print(503, "model unavailable")
'''
run_command("-c", demo)
""")
md("d2a", """## D2.A · Package the same service
Read the Dockerfile and identify the difference between the build and the runtime command. Find the non-root USER, then add a descriptive OCI title LABEL to your Dockerfile. Explain why the published port is bound to localhost in Compose. Compare the image's app and model copies with your Day 1 files. Optionally choose another unused host port in a local Docker environment; the container port must remain unchanged.
""")
files(2, ("Dockerfile", ".dockerignore", ".env.example"))
md("d2b", """## D2.B · Make Compose wait for model readiness
Inspect both services. Change the default host port in Compose to 8081 and update .env.example to match. Leave every internal 8000 reference untouched. The HTTP smoke task can only run after the API has a loaded model. Examine the Compose readiness command, then compare it to the full smoke script. As a controlled exercise in your own branch, set the readiness path to `/does-not-exist` in the smoke script, observe the failed readiness check in a practice run, and restore `/ready`. If class time is limited, explain the expected failure instead.
""")
files(2, ("compose.yaml", "scripts/smoke.py"))
md("d2c", """## D2.C · Check behavior and run real Docker in Actions
Add or explain one case for a missing or corrupt model. Check both stable prediction cases. Then change the checkpoint near the top to `STAGE = 2`, save/commit the same notebook, and open Actions. GitHub will materialize the project, install dependencies, run tests, build/start the image using Compose, and run the HTTP smoke task. The reference before extensions is **12 tests passed**; the smoke report should show normal, high, and invalid request=422.

If Docker is available on your device, download the green run's artifact and run `docker compose up --build --wait api`, then `docker compose run --rm --no-deps smoke` and `docker compose down -v`. Colab's Python tests alone do not count as the Docker result.
""")
files(2, ("tests/test_behavior.py",))
py("d2test", 'run("pytest", "-q")')
md("d3a", """## D3.A · Make a PR catch a breaking change
Read `.github/workflows/workshop.yml` in your repository. Identify what runs on a commit, what runs on a PR, and what runs on a new version tag. In GitHub, edit the workflow **on your own workshop branch** once: before “Install and test”, add a step named “Compile Python source” with `working-directory: build` and `run: python -m compileall -q app`, aligned with the other steps. Verify the step appears in the next run. This one infrastructure edit is outside the notebook. Keep all project code edits in the notebook. Open a PR from your workshop branch to `main`.

Set `STAGE = 3`. Rehearse a safe regression in your branch: change the threshold `score >= 0.5` to `score > 0.5` in `app/domain.py`. Save the notebook to GitHub, watch the threshold test fail, and capture the Actions URL. Restore the threshold, rerun checks, and commit again.
""")
files(3, ("pyproject.toml",))
md("d3b", """## D3.B · Review code and record evidence
Ask a peer or instructor to review the PR; don't self-approve a protected change. Check the API contract, tests, model/settings, container readiness, and permissions. Record the review below, link the relevant runs, and replace `pending` with `accept` only after resolving the feedback. Run the local checks, save the complete notebook to GitHub, and confirm green before merging. If branch protection is not available, follow the human merge gate: do not merge a red run.
""")
files(3, ("REVIEW.md",))
py("d3test", """run("ruff", "check", "app", "tests", "scripts")
run("ruff", "format", "--check", "app", "tests", "scripts")
run("mypy", "app")
run("pytest", "-q")
""")
md("d3c", """## D3.C · Publish, pull, and submit
After merging, wait for the matching green run on `main`. In GitHub Releases, draft a release and create a **new** tag `v1.0.0` targeting the verified default-branch commit, then publish. Actions checks the release again, pushes the image, and pulls and runs that exact image by digest in a fresh job. This is temporary staging, not a production endpoint. If package publishing is restricted, use the approved instructor repository; don't open visibility to fix access.

Submit the repository, reviewed PR, red and repaired runs, tag/release link, workflow URL with the exact image digest and staging PASS, and an Actions artifact containing the generated files. The reviewer must have access. Source of truth is the one notebook; no extra capstone starts today.
""")
notebook = {
    "nbformat": 4, "nbformat_minor": 5,
    "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                 "colab": {"name": "Awlawiya.ipynb", "toc_visible": True}},
    "cells": cells,
}
(ROOT / "notebooks" / "Awlawiya.ipynb").write_text(json.dumps(notebook, indent=1) + "\n")
