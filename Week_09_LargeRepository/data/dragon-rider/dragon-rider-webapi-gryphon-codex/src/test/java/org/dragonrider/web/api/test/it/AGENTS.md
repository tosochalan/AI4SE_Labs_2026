# Agent Guidance

Scope: `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Java package `org.dragonrider.web.api.test.it`. Keep classes in this package cohesive and follow neighboring API and test conventions.

## Direct inventory

0 subdirectories; 16 files; entries: `AbstractWebResourceTestIT.java`, `DRAGONRIDERResource2TestIT.java`, `FeatureResource2DeleteTestIT.java`, `FeatureResource2GetTestIT.java`, `FeatureResource2PostTestIT.java`, `FeatureResource2PutCreateTestIT.java`, `FeatureResource2PutUpdateAuth1TestIT.java`, `FeatureResource2PutUpdateAuth2TestIT.java` (+8 more).
