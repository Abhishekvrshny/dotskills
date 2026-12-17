---
name: bootstrap-python-repo
description: Scaffold a new Python package or FastAPI service, or set up packaging, a Makefile, and pytest in an unstructured Python repository.
---

# Bootstrap a Python repository

1. Inspect the target directory, repo instructions, existing code, Python version, packaging, dependency manager, and CI. Identify the intended entry point and first behavior. Use a package starter for a library or CLI foundation and a FastAPI starter when the request calls for an HTTP API. Keep the target's chosen Python version and tools.
2. In a new or empty directory, run the bundled [scaffold script](scripts/scaffold.py) from its installed location with an explicit target path. Use a lowercase project slug such as `task-api`; the script derives the import package `task_api`. Use `--kind fastapi` for an HTTP service or `--kind package` for a library foundation.

   ```sh
   python3 <path-to-this-skill>/scripts/scaffold.py task-api ./task-api --kind fastapi
   ```

   The starter targets Python 3.13 or newer and includes packaging, an isolated virtual environment workflow, a wheel build, and a smoke test. The script writes files only. For an existing repository, use the [starter files](assets/starter/) as references and incorporate missing pieces without replacing existing files. For a requested CLI, add a `[project.scripts]` entry and a test of its argument handling.
3. Implement the first behavior through the public entry point. Keep an HTTP app factory importable without starting a server. Put validation and serialization at the interface, and extract a capability module only when it has rules of its own. Read the [build and test reference](references/build-and-test.md) for how to add CI, generated HTTP bindings, or a container build when the project needs them.
4. When persistence is requested, use `wire-python-postgres` in this plugin to add storage for the first use case. Select the database and migration workflow to match the target repo.
5. Give the user the install, build, and test commands for the resulting repo. Follow its verification instructions and report the commands actually run, any missing prerequisites, and any checks that were skipped.
