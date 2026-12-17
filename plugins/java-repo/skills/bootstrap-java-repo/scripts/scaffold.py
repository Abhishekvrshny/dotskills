"""Write a Gradle library or Spring Boot starter to an empty directory."""

import argparse
from pathlib import Path
import re


STARTER = Path(__file__).resolve().parents[1] / "assets" / "starter"
JAVA_RESERVED = set(
    "abstract assert boolean break byte case catch char class const continue default do double "
    "else enum extends final finally float for goto if implements import instanceof int interface "
    "long native new package private protected public return short static strictfp super switch "
    "synchronized this throw throws transient try void volatile while true false null _".split()
)


def scaffold(destination: Path, project: str, package: str, kind: str) -> None:
    if destination.is_symlink() or (
        destination.exists()
        and (
            not destination.is_dir()
            or any(entry.name != ".git" for entry in destination.iterdir())
        )
    ):
        raise ValueError(f"Destination must be an empty directory or an empty Git checkout: {destination}")

    package_path = Path(*package.split("."))
    main = Path("src/main/java") / package_path
    test = Path("src/test/java") / package_path
    templates = {
        Path(".gitignore"): "gitignore.tmpl",
        Path("README.md"): "README.md.tmpl",
        Path("Makefile"): "Makefile.tmpl",
        Path("settings.gradle"): "settings.gradle.tmpl",
        Path("build.gradle"): "build.gradle.tmpl",
    }
    if kind == "library":
        templates[main / "ProjectInfo.java"] = "library/ProjectInfo.java.tmpl"
        templates[test / "ProjectInfoTest.java"] = "library/ProjectInfoTest.java.tmpl"
    else:
        templates[main / "Application.java"] = "spring-boot/Application.java.tmpl"
        templates[main / "http/HealthController.java"] = "spring-boot/HealthController.java.tmpl"
        templates[test / "ApplicationTest.java"] = "spring-boot/ApplicationTest.java.tmpl"

    spring_boot = kind == "spring-boot"
    substitutions = {
        "@PROJECT@": project,
        "@PACKAGE@": package,
        "@BUILD_FRAGMENTS@": (STARTER / kind / "dependencies.gradle.tmpl").read_text(encoding="utf-8").strip(),
        "@SPRING_PLUGIN@": "\n    id 'org.springframework.boot' version '4.1.2'" if spring_boot else "",
        "@JAVA_PLUGIN@": "java" if spring_boot else "java-library",
        "@RUN_HELP@": "\n\t@printf '%s\\n' 'make run            Run the Spring Boot app'" if spring_boot else "",
        "@RUN_TARGET@": "\n.PHONY: run\nrun:\n\t$(GRADLEW) bootRun\n" if spring_boot else "",
        "@RUN_DOCS@": (
            "\nRun the app with `make run`. The local health endpoint is `GET /healthz`.\n"
            if spring_boot
            else ""
        ),
    }

    rendered = {}
    for path, template in templates.items():
        contents = (STARTER / template).read_text(encoding="utf-8")
        for token, value in substitutions.items():
            contents = contents.replace(token, value)
        rendered[path] = contents.rstrip() + "\n"

    for path, contents in rendered.items():
        output = destination / path
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8") as stream:
            stream.write(contents)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="Lowercase project slug, such as inventory-api")
    parser.add_argument("destination", type=Path)
    parser.add_argument("--package", required=True, help="Java package, such as com.example.inventory")
    parser.add_argument("--kind", choices=("library", "spring-boot"), default="library")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", args.project):
        parser.error("project must be a lowercase slug")
    if any(
        not re.fullmatch(r"[a-z][a-z0-9_]*", part) or part in JAVA_RESERVED
        for part in args.package.split(".")
    ):
        parser.error("package must contain valid lowercase Java identifiers separated by dots")

    try:
        scaffold(args.destination, args.project, args.package, args.kind)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Scaffolded {args.project} in {args.destination}. Run make prerequisites from that directory.")


if __name__ == "__main__":
    main()
