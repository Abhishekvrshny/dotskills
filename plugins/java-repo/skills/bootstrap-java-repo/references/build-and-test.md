# Build and test a Java repository

Pin the Gradle Wrapper, Java toolchain, and major build plugins. Use the same Wrapper and JDK in local development and CI. `make prerequisites` generates the Wrapper once in the starter, using the installed Gradle version and the published distribution checksum. Commit `gradlew`, `gradlew.bat`, and both files under `gradle/wrapper/` so other contributors can run the build directly. If the JDK or Gradle release changes, update the toolchain, Wrapper checksum, bootstrap instructions, and coverage tooling together. See [Gradle Wrapper configuration](https://docs.gradle.org/current/userguide/gradle_wrapper.html) and [published release checksums](https://gradle.org/release-checksums/).

| Command | Responsibility |
| --- | --- |
| `make build` | Run Gradle's `build` lifecycle, including checks and packaging. |
| `make test` | Run JUnit and write JaCoCo XML and HTML reports. |
| `./gradlew test --tests 'com.example.SomeTest'` | Run a focused test class or method. |
| `make run` | Run the Spring Boot app locally with `bootRun`. |

Keep Make as a thin wrapper around Gradle. Use Gradle task inputs and dependencies for generation, compilation, and artifact staging so IDEs, local Make targets, and CI agree. Set CI's JDK explicitly and call the same targets. Stage the tested `bootJar` and Dockerfile into the image context with a Gradle `Sync` task if the service ships an image. Keep private repository credentials external and filter repository content to the dependency groups each repository owns. Pinning tools alone does not make a build hermetic.

## Choose a Gradle layout

- Use a single project for one artifact. Use a multi-project build with `include` and `project(...)` dependencies when components share one release boundary.
- Use `includeBuild` for separately buildable or publishable components. Give each included build its own settings and stable dependency coordinates. Confirm that group and artifact names match the module consumed locally or configure explicit substitution. Build a focused component with `./gradlew :included-build:build` and use a root aggregate task for CI.
- JPMS and Gradle boundaries address different concerns. Add `module-info.java` when the repo uses modules or needs enforced exports. If using JPMS, check Gradle dependencies, `requires`, exposed packages, and the specific reflective `opens` used by Spring or Hibernate.

## Add contract generation when needed

For a contract-first service, version the authored OpenAPI spec and shared references. Pin OpenAPI Generator, generate interfaces and DTOs under `build/`, declare the spec and referenced files as task inputs, and make compilation depend on generation. Implement the generated interfaces in handwritten controllers. When the generator filters operation IDs, update that filter when implementing a route. Lint the spec in CI and check actual responses against it. Keep generated code outside handwritten coverage numbers.

Commerce Platform uses these patterns in `settings.gradle`, the root `Makefile`, and `commerce-management/build.gradle`. Its root build aggregates independent builds. Ordering uses subprojects inside its included build for capabilities that ship together.
