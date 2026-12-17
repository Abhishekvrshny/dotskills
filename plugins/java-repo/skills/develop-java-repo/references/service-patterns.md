# Java service patterns

## Separate public contracts from capability behavior

In Commerce Platform, Management owns controller wiring, auth, request and response mapping, and SQL migrations. Merchant and Creative modules own the corresponding service behavior and persistence mappings. A typical request goes from a generated API interface to a handwritten controller and mapper, then to a constructor-injected service and repository. Use this responsibility split in an existing modular service. A small service can keep the same boundaries in packages.

Map transport validation, domain validation, and shared error responses consistently. A PATCH handler needs to distinguish omitted fields from a supplied null when clearing a value is part of the contract. A no-op should preserve audit data if that is the contract. Return DTOs or records from the service and resolve required lazy relationships within the transaction.

## Keep request context and side effects scoped

Take the audit actor from verified authentication context. Carry request identifiers through logging and adapters, and clear thread-local logging context at the request boundary. If the repo uses Java 25 `ScopedValue`, bind it around the operation and propagate needed immutable values explicitly across asynchronous boundaries. For JPA callbacks that read audit context, flush within the write scope. Keep the creation audit fields stable on update.

Wrap vendor clients, object storage, messaging, and caches behind capability-oriented interfaces when the service relies on substitutions or fakes. SQL and provider calls cannot share an atomic transaction. Decide what happens when the external call succeeds and the SQL write fails, including compensation or a persisted retry record, idempotency keys, and what readers can see mid-operation. Keep network latency outside database locks when possible. For async messaging, trace the actual acknowledgement or commit timing before claiming a delivery guarantee.

## Test the changed boundary

| Change | Verification |
| --- | --- |
| Rule or state transition | Plain JUnit with deterministic inputs and small fakes. |
| Web mapping or validation | MVC test through the route and the configured exception handler. |
| Runtime wiring or filter chain | Spring Boot integration with realistic filter behavior and fake vendor dependencies. |
| Schema, locking or database types | Run the real migrations and JPA against disposable MySQL. |
| Public OpenAPI contract | Regenerate and compile bindings, then assert representative response payloads and errors against the authored schema. |

Reference examples in Commerce Platform include `MerchantController` and its mappers, `DefaultMerchantService`, `DefaultCreativeService`, and the shared request and audit context classes. Apply each pattern where the target has the same ownership or failure boundary.
