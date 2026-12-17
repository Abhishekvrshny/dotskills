---
name: develop-java-repo
description: Implement Java features and fixes in existing libraries, applications, and services, including public APIs, build boundaries, and adapter behavior.
---

# Develop a Java repository

Start with the target's instructions, build configuration, task runner, CI, and nearest tests. Follow a comparable feature from the caller through the public interface and any services or adapters it uses. Identify where behavior, authorization, transaction boundaries, and error translation belong before editing.

- Put policy in the capability that owns it. Use records for immutable inputs and results when the target JDK supports them, enums for closed sets, and constructor injection for collaborators. Keep generated DTOs, persistence entities, and SDK types at their boundaries.
- For an API change, update the authored contract if it drives the server. Regenerate bindings and map transport DTOs to domain types in the delivery layer. Preserve omitted versus explicit null fields, documented error responses, and caller authorization.
- In a modular build, keep reusable ports small and use the application's configuration to select their adapters. Check build dependency direction and JPMS access, when used, before moving classes across modules.
- Read [service patterns](references/service-patterns.md) for guidance on application composition, request and audit scopes, external writes, and test selection. Use focused checks for the affected component and broader verification when contracts or shared modules change.
