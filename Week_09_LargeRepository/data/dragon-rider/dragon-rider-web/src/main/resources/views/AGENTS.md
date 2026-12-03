# Agent Guidance

Scope: `dragon-rider-web/src/main/resources/views`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Web presentation resources. Keep template/tag contracts aligned with their controllers and callers.

## Direct inventory

0 subdirectories; 15 files; entries: `view-404.html`, `view-audit.html`, `view-featureUsage.html`, `view-features.html`, `view-header.html`, `view-home.html`, `view-infos.html`, `view-messages.html` (+7 more).
