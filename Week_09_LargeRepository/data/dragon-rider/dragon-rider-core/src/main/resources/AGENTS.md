# Agent Guidance

Scope: `dragon-rider-core/src/main/resources`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Runtime resources and configuration. Treat filenames, schemas, and metadata as runtime contracts; update corresponding consumers/tests when needed.

## Direct inventory

0 subdirectories; 8 files; entries: `dragon-rider-1.2.0.xsd`, `dragon-rider-1.3.0.xsd`, `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd`, `schema-ddl-db2.sql`, `schema-ddl.sql`, `schema-drop.sql`.
