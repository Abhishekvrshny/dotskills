---
name: bootstrap-java-repo
description: Scaffold a new Java library or Spring Boot service, or set up a Gradle build, Make targets, and JUnit in an unstructured Java repo.
---

# Bootstrap a Java repository

1. Inspect the target's instructions, source layout, JDK, build tool and wrapper, and CI. Preserve existing versions and tooling. Choose a plain library for reusable Java code or Spring Boot when the first entry point is HTTP.
2. For a new project or an empty Git checkout, run the bundled [scaffold script](scripts/scaffold.py) with Python 3.9 or newer. Substitute the installed skill directory, project name, destination, and Java package. Choose `--kind library` for the library starter or `--kind spring-boot` for the HTTP starter. If the request specifies a different stack, follow that choice and use the starter as a reference.

   ```sh
   python3 "$skill_dir/scripts/scaffold.py" "$project_name" "$destination" \
     --package "$java_package" --kind spring-boot
   ```

   The script writes the source, Gradle build, Make targets, and smoke test. It uses Java 25 and Gradle 9.8.0. Run `make prerequisites` in the target with a JDK 25 and a system Gradle 9.8.0 to generate the pinned Wrapper. In a populated repository, use the [starter files](assets/starter/) as references and add the missing pieces in the repo's current style.
3. Implement the first behavior through the public entry point. Use a single Gradle project initially. When multiple modules have a clear ownership or publishing boundary, consult [build and test](references/build-and-test.md) for multi-project and composite layouts, contract generation, and CI.
4. Follow the target's persistence conventions when adding storage. Use `wire-java-mysql` when the service uses or needs MySQL through Spring. Follow the target's verification instructions and report which checks ran and which depended on unavailable tooling.
