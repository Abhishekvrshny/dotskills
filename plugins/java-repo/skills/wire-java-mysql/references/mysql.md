# Spring Boot and MySQL

## Wire the application

For a new Spring Boot 4 service, use its dependency BOM with `spring-boot-starter-data-jpa`, `spring-boot-starter-flyway`, and runtime dependencies `com.mysql:mysql-connector-j` and `org.flywaydb:flyway-mysql`. Match the target Boot line's artifact names and use its JDBC configuration to construct the pool. Bind the JDBC URL, username, and password from the deployment environment.

```properties
spring.datasource.url=${DB_URL}
spring.datasource.username=${DB_USERNAME}
spring.datasource.password=${DB_PASSWORD}
spring.flyway.locations=classpath:db/migration
spring.jpa.hibernate.ddl-auto=validate
spring.jpa.open-in-view=false
spring.jpa.properties.hibernate.jdbc.time_zone=UTC
```

The validation setting checks mappings without writing schema. Verify the target's data types and naming strategy before switching an existing service to validation. Use explicit scan packages or class markers if entities, repositories, or services are outside the app package. With JPMS, check Hibernate and Spring reflection access as well as compile-time module dependencies.

## Schema ownership and transactions

- Put `V1__*.sql` and later migrations under the service's `src/main/resources/db/migration/`. Use one Flyway history per owned database or schema and avoid pulling another service's migrations onto the runtime classpath. Use new migrations to revise already-applied scripts. Decide whether the application or a deployment job runs migrations.
- Put `@Transactional` on calls that enter through the Spring proxy. Use read-only transactions where useful and map from JPA entities in scope. Verify rollback semantics for checked exceptions. Use row locking or optimistic versioning only where the concurrency invariant requires it. If callbacks need a request-scoped actor, explicitly flush while that actor is still bound.
- Check MySQL column types, indexes, character sets, foreign keys, UTC timestamp precision, and JPA mappings together. If adopting UUIDv7 with binary UUID columns, test its round trip and identifier ordering. Protect replay boundaries with unique keys when handling retries.
- Keep rolling migrations compatible with deployed versions. Add nullable or compatible fields first when needed, backfill and verify, then enforce constraints or remove obsolete columns after old readers and writers have gone.

## Local and test databases

For local development, a Compose service can pin the intended MySQL version, expose a loopback port, keep a named volume, and wait on an authenticated database health check. Document how the host JVM reaches it. Put normal startup, teardown, and any data-reset command behind separate targets.

For integration coverage, use a disposable MySQL container, either through the Testcontainers JDBC driver or an explicitly managed container publishing datasource properties to Spring. Apply the same Flyway resources used in production, and test the resulting tables, entity mappings, and write semantics. Use a separately provisioned test database for an override. Ensure migration validation is deterministic on clean and representative existing schemas.

Commerce Platform's working example is `commerce-management`, including `ManagementApplication.java`, `application.properties`, its Flyway resources, and `ManagementSchemaMigrationTest`. Ordering owns its own migration history. Check each application's dependencies and configuration before assuming the presence of SQL files implies runtime wiring.
