---
name: develop-python-repo
description: Implement Python features and fixes in an existing package or service, including changes across API, domain, adapters, and tests.
---

# Develop a Python repository

Read the repo instructions, `pyproject.toml`, Makefile or task runner, CI, and the nearest tests. Trace an existing feature from its public entry point through application logic and adapters. Identify who owns validation, transactions, external retries, and exception translation before editing.

- Put behavior and invariants in the capability that owns them. Use typed functions, dataclasses or enums where they express a real domain concept. Keep HTTP, Pydantic, ORM, and vendor types at the relevant boundary.
- Let use cases orchestrate policy and injected dependencies. Use a small `Protocol` when the core needs a persistence or provider dependency. Adapt framework models, ORM records, and vendor responses to core types at those boundaries. Wire concrete implementations in an app factory or composition root.
- Preserve callers' contracts, including error semantics, signature defaults, optional fields, and existing persisted data. Update the authored OpenAPI spec first if it controls a changed route. Regenerate derived files through the repo's task.
- For the first feature crossing layers, or for a feature that combines a provider and database, read [service patterns](references/service-patterns.md). Use the target repo's existing architecture for ordinary edits and introduce new seams only where the change needs them.
- Choose the verification level that exercises the changed behavior. Use domain or use-case tests with deterministic fakes, transport tests through the real routing layer, and real database tests for database semantics. Follow the target's instructions for focused checks, build, and full tests. Report skips and prerequisites.
