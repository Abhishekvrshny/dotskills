# PostgreSQL integration

## Runtime and transaction ownership

1. Load a project-specific DSN (for example, `DATABASE_DSN_URL`) from the environment at the settings boundary. Publish only an example using local credentials. With SQLAlchemy and psycopg v3, use `postgresql+psycopg://` for both runtime and migrations. If accepting shorter `postgresql://` values, normalize consistently and preserve percent encoding.
2. Construct one `AsyncEngine` and `async_sessionmaker(engine, expire_on_commit=False)` per app instance in the composition root. Inject the factory into concrete repositories. Dispose the engine on application shutdown. Open a session per operation or unit of work and keep it scoped to one async task.
3. For a read, use `async with sessions() as session`. For a write owned by one repository, use `async with sessions.begin() as session` to commit on success and roll back on an exception. When several writes must succeed together, let their use case own one transaction through a unit of work and pass the same session to its adapters. Avoid inner commits that break atomicity. Map records to domain values while the session is open, fetching any related data explicitly.
4. Keep ORM mappings separate from domain types. Put constraints and indexes in the database for invariants and query shapes the database owns. Translate expected integrity errors at the adapter boundary and preserve unexpected errors for normal error handling.

## Migrations

Import every model managed by Alembic before assigning `target_metadata` in `alembic/env.py`. Use shared declarative metadata when tables across capabilities reference one another. Bridge async SQLAlchemy connections to Alembic with `connection.run_sync` and dispose the migration engine. When using Alembic's ConfigParser-backed URL setting, escape literal percent signs in `set_main_option` values.

Treat autogenerate as a draft. Review renames, indexes, foreign keys, non-null additions to populated tables, and any emitted drops. Exclude tables outside the application's ownership when sharing a database. For rolling deploys, add compatible schema first, backfill as needed, and remove the old shape only once all live code has migrated. Review the downgrade or document the recovery plan when the change loses data.

Useful Make targets are `local-dependencies-up` and `local-dependencies-down` for Compose, `db-migrate` for `alembic upgrade head`, and `db-current` for the current revision. Use a project-scoped Compose service with a health check and a local data volume. Keep teardown, volume deletion, schema resets, and migrations against shared databases outside the normal build and test path.

## Test isolation

Provision a fresh PostgreSQL database or schema for integration tests and apply the real migrations to it. Read its DSN from a dedicated setting such as `TEST_DATABASE_URL`. If no disposable database is supplied, skip the integration checks explicitly and report that they were skipped. Never fall back to the application DSN. Close sessions and dispose engines in fixture teardown. Use PostgreSQL for checks involving its constraints, upserts, transaction behavior, extensions, or partitions.

Agent Studio demonstrates this through `src/infrastructure/database.py`, `src/bootstrap/{app,container}.py`, capability repositories, `alembic/env.py`, `docker-compose.local.yml`, and its opt-in PostgreSQL tests. Its provider, encryption, and infrastructure fixtures are service-specific.
