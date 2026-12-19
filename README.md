# dotskills

A marketplace for Claude Code and Codex plugins.

## Python Repository

Install `python-repo@dotskills` to use these skills.

| Skill | Use it to |
| --- | --- |
| `bootstrap-python-repo` | Scaffold a Python package or FastAPI service with a `src/` layout, packaging, a Makefile, and pytest. |
| `develop-python-repo` | Implement features in an existing repo while preserving its interfaces, dependencies, and build workflow. |
| `wire-python-postgres` | Connect PostgreSQL through SQLAlchemy and Alembic, and set up isolated database tests. |

In Codex, register the checkout with `codex plugin marketplace add .` and install **Python Repository** from the Plugins directory. In a Claude Code session at the repo root, run `/plugin marketplace add ./` and `/plugin install python-repo@dotskills`. In a target repo, ask for the task directly or select the skill by name.

## Java Repository

Install `java-repo@dotskills` to use these skills.

| Skill | Use it to |
| --- | --- |
| `bootstrap-java-repo` | Scaffold a Java 25 Gradle library or Spring Boot service with a Makefile, JUnit, and JaCoCo. |
| `develop-java-repo` | Work across Java modules, Spring application boundaries, and OpenAPI contracts. |
| `wire-java-mysql` | Add Spring Data JPA persistence with MySQL, Flyway, and isolated integration tests. |

Select **Java Repository** in the Codex Plugins directory, or run `/plugin install java-repo@dotskills` in Claude Code after adding the marketplace.

## Add a plugin

Add a plugin entry to `.claude-plugin/marketplace.json`. This shared catalog is discovered directly by Claude Code and supported by Codex for compatibility. Keep each plugin under `plugins/<plugin-name>/` and include the manifests required by both clients.

See [AGENTS.md](AGENTS.md) for the repository structure and contribution rules.

