---
name: wire-java-mysql
description: Add or change MySQL persistence in a Java service using Spring Data JPA, JDBC configuration, Flyway migrations, and disposable database integration tests.
---

# Wire MySQL into a Java service

1. Inspect the app entry point, existing datasource properties and active profiles, entity and repository packages, Gradle dependencies, migrations, and test fixtures. Identify the service that owns the schema. Follow [the MySQL wiring reference](references/mysql.md) for dependencies and configuration.
2. Add one vertical slice with a migration, entity or mapping, repository, and transactional service method. Keep DTO conversion inside the transaction when it needs lazy data. Wire explicit component, entity, or repository scanning when those types live outside the app's root package.
3. Let Flyway own the schema and keep credentials in the runtime environment. Review migrations against a fresh database and existing data. Keep test and local database settings separate and align their engine versions with the intended deployment.
4. Verify SQL behavior, mapping, constraints, and writes through the changed entry point using the project's MySQL integration setup. If using a disposable container, surface unavailable Docker prerequisites or skipped tests. Never fall back to an application datasource for tests.
