# Service patterns

## Follow one capability from request to storage

For a feature such as creating a project, the HTTP or CLI handler converts input into an application command and maps the result or a typed error to its public contract. The use case enforces the rules that depend on existing data or a provider. The domain owns invariants that hold regardless of the caller. A repository adapter maps stored records to domain values. A provider adapter implements the same kind of seam around its HTTP client or SDK.

In a service with several capabilities, group these files by capability. `<capability>/domain.py`, `application.py`, `ports.py`, `repository.py`, and `persistence.py` are useful names as responsibilities emerge. Put shared HTTP/MCP adapters under `interfaces/`, database and external client primitives under `infrastructure/`, and dependency construction under `bootstrap/`. A small feature can start in one module.

Inject the dependency that the use case actually needs. If a query only needs to load a record, its port can consist of one typed method. Keep database transactions short and avoid holding them open during network requests. If a use case must coordinate a provider call and a database write across retries, decide how to identify a repeated operation, persist or recover intermediate state, and report partial failure before adding retries.

Use structured errors and request context at adapter boundaries. Pass caller identity and scope through application and repository calls when access depends on them. Apply owner predicates when querying stored data. Keep credentials and sensitive fields out of logs and public responses.

## Pick tests by failure mode

| Change | Check |
| --- | --- |
| Invariant or decision | Call the domain function or use case directly with small fakes. |
| Request parsing or error mapping | Exercise the actual route with an in-process ASGI client and replace external ports. Run app lifespan explicitly when the test depends on startup or cleanup. |
| SQL, constraints, or migrations | Use a disposable PostgreSQL instance and the real migrations and repository. |
| Published HTTP contract | Validate the authored spec, regenerate bindings, and exercise the changed route with the generated types. |

Agent Studio examples include `src/bootstrap/{app,container}.py`, `src/interfaces/http/controllers.py`, and `src/agents/{domain,application,ports,repository,persistence}.py`. The app factory assembles adapters once and lifespan handles cleanup. The same core can be called through multiple transports.
