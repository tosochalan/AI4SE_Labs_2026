# Agent Guidance

Scope: `dragon-rider-web/src/main/resources/static/js/jqplot/plugins`. This file applies to this directory; deeper `AGENTS.md` files add more specific guidance.

## Project context

DRAGONRIDER is a Java 8 Maven multi-module project for runtime feature toggles. The root `pom.xml` is the parent/aggregator. Preserve module boundaries, existing public contracts, and Java 8 compatibility.

## Working guidance

- Read the nearest `pom.xml`, relevant implementation, and related tests before making changes.
- Keep changes local to this module/package; update focused tests when behavior changes. Do not edit generated or vendored assets unless required.
- Run a focused Maven test/build for the affected module (for example, `mvn -pl <module> -am test`) and report any environment-related failures.

## Local focus

Local scope: `dragon-rider-web/src/main/resources/static/js/jqplot/plugins`. Follow the nearest module’s conventions and keep changes limited to this area unless a related caller or test must change.

## Direct inventory

0 subdirectories; 30 files; entries: `jqplot.BezierCurveRenderer.min.js`, `jqplot.barRenderer.min.js`, `jqplot.blockRenderer.min.js`, `jqplot.bubbleRenderer.min.js`, `jqplot.canvasAxisLabelRenderer.min.js`, `jqplot.canvasAxisTickRenderer.min.js`, `jqplot.canvasOverlay.min.js`, `jqplot.canvasTextRenderer.min.js` (+22 more).
