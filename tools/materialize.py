"""Extract literal file cells without executing arbitrary notebook cells."""
import argparse
import ast
import json
from pathlib import Path

ALLOWED = (
    ("app/__init__.py", "app/domain.py", "app/model_adapter.py", "app/settings.py",
     "app/main.py", "model/priority.json", "requirements.txt", "requirements-dev.txt",
     "tests/test_core.py", "tests/test_api.py"),
    ("Dockerfile", "compose.yaml", ".dockerignore", ".env.example",
     "scripts/smoke.py", "tests/test_behavior.py"),
    ("pyproject.toml", "REVIEW.md"),
)


def materialize(notebook: Path, dest: Path, override: int | None = None) -> int:
    items: dict[str, str] = {}
    stage = None
    allowed = set().union(*ALLOWED)
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    for cell in cells:
        source_code = "".join(cell["source"])
        marker = next(iter(source_code.splitlines()), "")
        tags = set(cell.get("metadata", {}).get("tags", []))
        if marker in ("# workshop-state", "# project-file"):
            tags.add(marker[2:])
        if cell["cell_type"] != "code" or not {"workshop-state", "project-file"}.intersection(tags):
            continue
        statements = ast.parse(source_code).body
        if len(statements) != 1:
            raise ValueError("Keep exactly one statement in each marked cell")
        node = statements[0]
        if "workshop-state" in tags:
            if (stage is not None or not isinstance(node, ast.Assign) or len(node.targets) != 1
                    or not isinstance(node.targets[0], ast.Name) or node.targets[0].id != "STAGE"):
                raise ValueError("Expected one STAGE assignment")
            stage = ast.literal_eval(node.value)
            if type(stage) is not int or stage not in (1, 2, 3):
                raise ValueError("STAGE must be 1, 2 or 3")
            continue
        if (not isinstance(node, ast.Expr) or not isinstance(node.value, ast.Call)
                or not isinstance(node.value.func, ast.Name) or node.value.func.id != "write"
                or node.value.keywords or len(node.value.args) != 2):
            raise ValueError("Expected write('file', 'text')")
        path, source = (ast.literal_eval(arg) for arg in node.value.args)
        if not isinstance(path, str) or path not in allowed or path in items:
            raise ValueError(f"Unexpected or duplicate file: {path}")
        if not isinstance(source, str) or len(source) > 100_000:
            raise ValueError(f"Invalid file content: {path}")
        items[path] = source
    if stage is None:
        raise ValueError("Missing STAGE cell")
    stage = override or stage
    expected = set().union(*ALLOWED[:stage])
    if expected - items.keys():
        raise ValueError(f"Missing files: {sorted(expected - items.keys())}")
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError("Use a fresh output directory")
    root = dest.resolve()
    for path in sorted(expected):
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(items[path], encoding="utf-8")
    return stage


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--stage", type=int, choices=[1, 2, 3])
    args = parser.parse_args()
    print(materialize(args.notebook, args.dest, args.stage))
