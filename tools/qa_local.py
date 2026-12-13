"""Reproduce the instructor's local checks with a fresh temporary workspace."""
import argparse
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from materialize import materialize

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks/Awlawiya.ipynb"


def command(project, *args, ok=True):
    result = subprocess.run(
        [sys.executable, "-m", *args], cwd=project, text=True, capture_output=True
    )
    if ok and result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return result


def main(execute_cells=False):
    raw = json.loads(NOTEBOOK.read_text())
    ids = [c["id"] for c in raw["cells"]]
    assert len(set(ids)) == len(ids) and all(c["id"] == c["metadata"]["id"] for c in raw["cells"])
    total = 0
    for day in (1, 2, 3):
        html = (ROOT / f"docs/day{day}.html").read_text()
        slides = re.findall(r'<section class="slide" id="s(\d+)"', html)
        assert list(map(int, slides)) == list(range(1, 21))
        assert len(re.findall(r"#scrollTo=", html)) == 20
        assert set(re.findall(r"#scrollTo=([a-z0-9-]+)", html)) <= set(ids)
        total += len(slides)
    print(f"PASS {total} slide-to-cell links, {len(ids)} unique notebook cells", flush=True)

    with tempfile.TemporaryDirectory(prefix="awlawiya-check-") as path:
        parent = Path(path)
        for stage, expected in [(1, 7), (2, 12), (3, 12)]:
            project = parent / f"day{stage}"
            materialize(NOTEBOOK, project, stage)
            result = command(project, "pytest", "-q")
            assert f"{expected} passed" in result.stdout, result.stdout
            print(f"PASS stage {stage}: {expected} tests", flush=True)
        print(command(project, "ruff", "check", "app", "tests", "scripts").stdout.strip())
        print(command(project, "ruff", "format", "--check", "app", "tests", "scripts").stdout.strip())
        print(command(project, "mypy", "app").stdout.strip())

        broken = project / "app/domain.py"
        source = broken.read_text()
        broken.write_text(source.replace("score >= 0.5", "score > 0.5"))
        failure = command(project, "pytest", "-q", ok=False)
        assert failure.returncode == 1 and "1 failed" in failure.stdout and "test_threshold_boundary" in failure.stdout
        broken.write_text(source)
        assert "12 passed" in command(project, "pytest", "-q").stdout
        print("PASS controlled regression failed once and repair returned to 12 passes", flush=True)

        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        endpoint = f"http://127.0.0.1:{port}"
        service = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", "--port", str(port)],
            cwd=project, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        try:
            for _ in range(20):
                check = subprocess.run([sys.executable, "scripts/smoke.py", endpoint, "--ready-only"],
                                       cwd=project, capture_output=True)
                if check.returncode == 0:
                    break
                if service.poll() is not None:
                    raise RuntimeError("Uvicorn stopped")
                time.sleep(0.2)
            subprocess.run([sys.executable, "scripts/smoke.py", endpoint], cwd=project, check=True)
        finally:
            service.terminate()
            service.wait(timeout=5)
        if execute_cells:
            original = Path.cwd()
            os.chdir(parent)
            try:
                context: dict[str, object] = {}
                for cell in raw["cells"]:
                    if cell["cell_type"] == "code":
                        exec(compile("".join(cell["source"]), f"notebook:{cell['id']}", "exec"), context)
            finally:
                os.chdir(original)
            print("PASS all notebook code cells from a fresh runtime", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute-cells", action="store_true")
    main(parser.parse_args().execute_cells)
