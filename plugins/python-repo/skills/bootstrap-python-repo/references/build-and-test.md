# Build and test workflow

The starter uses a `src/<package>/` layout, setuptools, and a `dev` extra in `pyproject.toml`. It installs the project in editable mode for development and uses `python -m build --wheel` for the release artifact. Choose the target Python version deliberately and align `requires-python`, Make, CI, and any container base image. If the repo already uses a lockfile or a pinned requirements workflow, keep that workflow as the dependency source.

| Target | Responsibility |
| --- | --- |
| `make install` | Create the virtual environment and install the project with development dependencies. |
| `make build` | Build a wheel into `dist/` using the same interpreter as development. |
| `make test` | Run pytest through that interpreter. To run an individual test, pass its node ID to `.venv/bin/python -m pytest`. |
| `make run` | Start the local HTTP service when the project has one. |

Run `make install` before the other targets. CI can run install, build, and test in sequence using the pinned Python toolchain. Exercise the built wheel in a clean environment if distribution, imports, or package data changed. The ordinary test suite should run without live dependencies. Add a separate CI job with a disposable database when database coverage is required.

For a contract-first API, treat the authored specification as the public contract. Pin the generator version, keep templates and adapters under source control, and regenerate derived bindings during build and test. Give CI a command that validates the spec, regenerates, and compiles the generated package. Map generated request and response models in handwritten handlers. Keep generated output in a dedicated directory and follow the target repo's tracking policy.

If the service ships as a container, make that build explicit. Use a build stage for generation and packaging when needed, keep build tools out of the runtime image, and include any data the installed application reads, such as templates or the OpenAPI spec. Keep migrations callable independently of the application image startup.
