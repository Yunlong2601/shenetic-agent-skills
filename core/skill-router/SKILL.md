---
name: shenetic-skill-router
description: Select the smallest verified skill for a task without mixing projects or loading unrelated guides.
version: 1.0.0
---
# Skill router
1. Identify requested outcome, target project, environment, constraints and allowed changes. Read target AGENTS.md and current task.
2. Consult registry.json for explicit trigger and exclusions; select the best fitting active skill. Planned/retired entries are not callable. If equally relevant, prefer target-project skill and load at most one additional cross-cutting skill for a concrete need.
3. Open the selected SKILL.md and only relevant references. Never load every category, invent a missing skill or run an unknown external tool.
4. Tools and model presence are separate from skills; verify capability and permissions before execution. Fall back to actual available evidence or report blocked.
5. Return tested outcome, limitations, artifacts and next steps; preserve target-project status. Proposed company-level lessons require quality review and versioned changes.
