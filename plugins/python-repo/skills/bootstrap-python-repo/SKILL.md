---
name: bootstrap-python-repo
description: Scaffold a new Python package or FastAPI service, or set up packaging, a Makefile, and pytest in an unstructured Python repository.
---

# Bootstrap a Python repository

1. Inspect the target directory, repo instructions, existing code, Python version, packaging, dependency manager, and CI. Identify the intended entry point and first behavior. Use a package starter for a library or CLI foundation and a FastAPI starter when the request calls for an HTTP API. Keep the target's chosen Python version and tools.
2. In a new or empty directory, run the bundled [scaffold script](scripts/scaffold.py). Substitute the installed skill directory, a lowercase project name, and the destination. The script converts hyphens in the name to underscores for the import package. Choose `--kind fastapi` for the HTTP starter or `--kind package` for the library starter. If the request specifies a different stack, follow that choice and use the starter as a reference.

   ```sh
   python3 "$skill_dir/scripts/scaffold.py" "$project_name" "$destination" --kind fastapi
   ```

   The starter targets Python 3.13 or newer and includes packaging, an isolated virtual environment workflow, a wheel build, and a smoke test. The script writes files only. For an existing repository, use the [starter files](assets/starter/) as references and incorporate missing pieces without replacing existing files. For a requested CLI, add a `[project.scripts]` entry and a test of its argument handling.
3. Implement the first behavior through the public entry point. Keep an HTTP app factory importable without starting a server. Put validation and serialization at the interface, and extract a capability module only when it has rules of its own. Read the [build and test reference](references/build-and-test.md) for how to add CI, generated HTTP bindings, or a container build when the project needs them.
4. When persistence is requested, follow the target's database and migration conventions. Use `wire-python-postgres` when the service uses or needs PostgreSQL.
5. Give the user the install, build, and test commands for the resulting repo. Follow its verification instructions and report the commands actually run, any missing prerequisites, and any checks that were skipped.
