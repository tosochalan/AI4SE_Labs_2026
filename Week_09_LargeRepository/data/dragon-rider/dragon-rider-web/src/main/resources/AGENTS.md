# Agent Guidance

Scope: `dragon-rider-web/src/main/resources`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Runtime resources and configuration. Treat filenames, schemas, and metadata as runtime contracts; update corresponding consumers/tests when needed.

## Direct inventory

3 subdirectories; 13 files; entries: `META-INF`, `static`, `views`, `dragon-rider-embedded.css`, `dragon-rider-embedded.js`, `dragon-rider-messages.properties`, `dragon-rider-messages_de.properties`, `dragon-rider-messages_en.properties` (+8 more).
