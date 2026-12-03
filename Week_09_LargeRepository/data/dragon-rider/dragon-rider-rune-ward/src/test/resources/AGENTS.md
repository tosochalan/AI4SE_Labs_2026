# Agent Guidance

Scope: `dragon-rider-rune-ward/src/test/resources`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Test resources. Keep fixture data minimal, deterministic, and scoped to the tests that consume it.

## Direct inventory

0 subdirectories; 7 files; entries: `applicationContext-dragon-rider-placeholder.xml`, `applicationContext-dragon-rider-rune-ward-test.xml`, `applicationContext-no-annotation.xml`, `dragon-rider-test.xml`, `springctx-dragonridertags-1.xml`, `springctx-dragonridertags-2.xml`, `springctx-dragonridertags-3.xml`.
