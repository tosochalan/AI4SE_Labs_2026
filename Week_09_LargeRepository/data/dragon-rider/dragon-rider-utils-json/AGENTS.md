# Agent Guidance

Scope: `dragon-rider-utils-json`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

JSON utility module; preserve serialization behavior and compatibility with callers.

## Direct inventory

1 subdirectories; 1 files; entries: `src`, `pom.xml`.
