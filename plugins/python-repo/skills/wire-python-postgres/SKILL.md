---
name: wire-python-postgres
description: Add or change PostgreSQL persistence in a Python service, including SQLAlchemy session wiring, repository adapters, Alembic migrations, and database tests.
---

# Wire PostgreSQL into a Python service

1. Inspect the target's settings, database driver and ORM, app lifecycle, current schema and migrations, transaction boundaries, and integration fixtures. Extend its existing stack. For a new async FastAPI service starting with PostgreSQL, use SQLAlchemy's async API with psycopg and version the schema in Alembic.
2. Read [the PostgreSQL wiring reference](references/postgres.md) and implement one use case end to end. Feed the DSN from runtime settings to the composition root and inject the session factory into repositories. Return domain values from the repository port. Let the app own engine cleanup and choose a single owner for each write transaction.
3. Add or update model metadata and a reviewed Alembic revision together. Account for existing rows, deploy order, and database constraints. Apply migrations separately from app startup. Keep real DSNs and secrets outside committed configuration.
4. Expose local dependency and migration commands through the project's task runner when bootstrapping. Run normal tests with fakes and run repository or migration checks against explicitly provisioned disposable PostgreSQL when available. Keep database-dependent checks out of the default suite unless the repo provisions that database by default.
