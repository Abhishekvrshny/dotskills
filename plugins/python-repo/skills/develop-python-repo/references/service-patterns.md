# Service patterns

## Follow one capability from request to storage

An HTTP or CLI handler converts input into an application command and maps the result or a typed error to its public contract. The use case enforces rules that depend on existing data or a provider. The domain owns invariants that hold regardless of the caller. A repository adapter maps stored records to domain values. A provider adapter translates between the application's types and an external client or SDK.

In a service with several capabilities, group related behavior and adapters by capability and follow the target's layout. Keep shared transport and integration code in focused packages when several capabilities use it. A small feature can start in one module. A composition entry point such as an app factory can assemble the adapters and manage their lifetime.

Inject the dependency that the use case actually needs. If a query only needs to load a record, its port can consist of one typed method. Keep database transactions short and avoid holding them open during network requests. If a use case must coordinate a provider call and a database write across retries, decide how to identify a repeated operation, persist or recover intermediate state, and report partial failure before adding retries.

Use structured errors and request context at adapter boundaries. Pass caller identity and scope through application and repository calls when access depends on them. Apply owner predicates when querying stored data. Keep credentials and sensitive fields out of logs and public responses.

## Pick tests by failure mode

| Change | Check |
| --- | --- |
| Invariant or decision | Call the domain function or use case directly with small fakes. |
| Request parsing or error mapping | Exercise the actual route with an in-process ASGI client and replace external ports. Run app lifespan explicitly when the test depends on startup or cleanup. |
| SQL, constraints, or migrations | Use a disposable PostgreSQL instance and the real migrations and repository. |
| Published HTTP contract | Validate the authored spec, regenerate bindings, and exercise the changed route with the generated types. |
