---
name: shenetic-ai-playtesting
description: Test actual playable games through normal controls, separate diagnostic inspection and automated regression; compare milestone experience with real evidence.
version: 1.0.0
---
# AI playtesting

Use for exploratory player UX, gameplay QA, milestone comparison and game regression. Do not use for code-only review or as authorization to edit gameplay. This is a reusable workflow; target-project rules, engine, data, paths and release gates win.

## Establish the contract
Read target AGENTS.md/current state; identify actual executable/build, hash or commit, platform, resolution, controls, scenario, seed/fixture, scope and budget. Prepare distinct disposable saves and logs; avoid real saves, settings and other agents' processes. Use normal desktop input and a supported capture method. Keep game code/art unchanged unless separate edit scope is approved.

## Three evidence lanes
A. Blind player: start actual current build, use visible UI and ordinary inputs only. No invisible state, callbacks, teleport, perfect input shortcuts or hidden hints. Track first hesitation, wrong clicks, progress, error, feedback and recovery. Record screenshot at each checkpoint/failure.
B. Diagnostics: after A is recorded, inspect source, console, scene, state, editor tools and deterministic fixtures if supported. Record time overrides, bypasses and direct state manipulation separately. Do not convert diagnostic success to normal-player pass. Investigate environmental blockers separately.
C. Regression: run target-project unit/integration/player test gates. Keep failures, skipped tests and results. Validate real packaged player and actual persistence where required; don't infer from compilation. Do not weaken existing tests or claim performance without measurements.

## Comparable evidence
Declare expected checkpoints before playing. For each: ID, expected, observed, result PASS/FAIL/BLOCKED/NOT RUN, screenshot/log, exact repro, severity/confidence, timing/input count if measured. Compare baseline/candidate with same scenario, fixture, resolution and input method; account for RNG and differences. Score navigation, visual consistency, readability, feedback and pacing only when observed; otherwise N/A. Do not generate fake evidence. If screenshot capture cannot export, mark limitation.
Use normal-player interaction for UI discoverability, visual quality, economy/reward clarity, failure/recovery and actual save/relaunch. Adapt to project genre. Diagnosis can use existing Unity MCP/editor or another supported engine tool; discover live capability rather than assume. Install no unreviewed bridge. Evaluate optional dependencies in isolated worktree, and never merge without authorization.
Stop owned processes or leave an explicit live handoff. Preserve baseline/candidate logs and screenshots in target project. Use REPORT-TEMPLATE.md. Provide actual observations, unresolved blockers, test statuses and next step. Record durable project-specific findings in project brain, not in this library.

Provenance: original synthesis of Awesome GameDev Game Loop v3.1.0, Agent-fabric Unity Game Testing v0.1.0, and reviewed Gamebrew concepts. See SOURCES.md. Pilot; originating Unity player had partial route evidence and isolated title-capture smoke, not full coverage.
