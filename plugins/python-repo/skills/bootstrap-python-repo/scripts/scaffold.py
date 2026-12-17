"""Write a package or FastAPI starter into an empty project directory."""

import argparse
import keyword
import re
from pathlib import Path


STARTER_DIR = Path(__file__).resolve().parents[1] / "assets" / "starter"
PROJECT_FILES = {
    "README.md": "README.md.tmpl",
    "pyproject.toml": "pyproject.toml.tmpl",
    "Makefile": "Makefile.tmpl",
    ".gitignore": "gitignore.tmpl",
}


def scaffold(destination: Path, project: str, package: str, kind: str) -> None:
    if destination.is_symlink():
        raise ValueError(f"Destination is a symlink: {destination}")
    if destination.exists() and (
        not destination.is_dir()
        or any(entry.name != ".git" for entry in destination.iterdir())
    ):
        raise ValueError(f"Destination must be an empty directory or an empty Git checkout: {destination}")

    files = {
        **PROJECT_FILES,
        f"src/{package}/__init__.py": "init.py.tmpl",
        "tests/test_smoke.py": f"{kind}/test_smoke.py.tmpl",
    }
    if kind == "fastapi":
        files[f"src/{package}/app.py"] = "fastapi/app.py.tmpl"

    substitutions = {
        "@PROJECT@": project,
        "@PACKAGE@": package,
        "@DEPENDENCIES@": '"fastapi", "uvicorn"' if kind == "fastapi" else "",
        "@DEV_DEPENDENCIES@": '"build", "pytest", "httpx"' if kind == "fastapi" else '"build", "pytest"',
        "@RUN_DOCS@": (
            "\nStart the API with `make run`. The local health endpoint is `GET /healthz`.\n"
            if kind == "fastapi"
            else ""
        ),
        "@RUN_TARGET@": (
            f'\n.PHONY: run\nrun:\n\t"$(VENV_PYTHON)" -m uvicorn {package}.app:create_app --factory\n'
            if kind == "fastapi"
            else ""
        ),
    }
    rendered_files = {}
    for path, template in files.items():
        contents = (STARTER_DIR / template).read_text(encoding="utf-8")
        for token, value in substitutions.items():
            contents = contents.replace(token, value)
        rendered_files[path] = contents

    for path, contents in rendered_files.items():
        output = destination / path
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8") as new_file:
            new_file.write(contents)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="A lowercase project slug, for example task-api")
    parser.add_argument("destination", type=Path)
    parser.add_argument("--kind", choices=("package", "fastapi"), default="package")
    args = parser.parse_args()

    package = args.project.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", args.project) or keyword.iskeyword(package):
        parser.error("project must be a lowercase slug that maps to a valid Python package name")

    try:
        scaffold(args.destination, args.project, package, args.kind)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Scaffolded {args.project} in {args.destination}. Run make install from that directory.")


if __name__ == "__main__":
    main()
