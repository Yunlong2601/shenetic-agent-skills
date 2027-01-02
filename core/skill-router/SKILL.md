---
name: shenetic-skill-router
description: Choose which skill to load when an agent does not list skills by itself, or when several skills seem to fit. Confirms the project first and loads as little as possible.
version: 1.1.0
---
# Skill router

If your tool already lists skills and one clearly fits, load that one and skip this file.

1. **Confirm the project.** Name the folder or repository the user means and read its own instruction file. If the request could mean two projects, ask. Do not guess from memory, a similar name or the last session. See [project isolation](../PROJECT-ISOLATION.md).
2. **Decide if a skill is needed.** Questions, small edits and anything the project already explains need none.
3. **Pick one.** A project's own skill for the task wins. Otherwise match the request to `triggers` in `registry.json` and drop any skill whose `exclusions` apply. Skip `retired` entries. Planned domains have no skills.
4. **Add a second only for a separate need** the first does not cover. Never load a category or the whole library.
5. **Open only that `SKILL.md`.** Open its references when a step calls for them.
6. **No match:** say so and work from the project's documentation. Do not invent a skill or install one.

A skill never grants permission. Check that the tools it mentions exist here before relying on them.
