# Shenetic Agent Skills

Small, reusable skills for AI coding agents, written as plain `SKILL.md` files. The aim is a library where each skill says what it does, what it does not do, and how much evidence stands behind it.

**This is Shenetic's internal working library.** It is publicly visible, but no licence is granted for reuse yet. A separate open-source library for others is planned and does not exist yet.

It is early: six skills, all still pilots.

## What is here

| Skill | What it does | Status | Evidence so far |
| --- | --- | --- | --- |
| [`shenetic-ai-playtesting`](skills/game-development/ai-playtesting/SKILL.md) | Playtest a real game build with normal controls, keeping blind play, diagnostics and regression tests as separate evidence | **Pilot** | One Unity game: a partial real-player run and a scripted title-screen capture. Not tried on other engines |
| [`shenetic-ai-handoff`](skills/ai-engineering/ai-handoff/SKILL.md) | Pass unfinished work between agents or devices | **Pilot** | Written from real handoff notes. Not benchmarked |
| [`shenetic-game-vfx`](skills/game-development/game-vfx/SKILL.md) | Make game effects readable and part of the scene | **Pilot** | Written from project notes. Not benchmarked |
| [`shenetic-game-ui`](skills/game-development/game-ui/SKILL.md) | Design and review game HUDs and menus | **Pilot** | Written from project notes and one playtest. Not benchmarked |
| [`shenetic-unity-gameplay`](skills/game-development/unity-gameplay/SKILL.md) | Combat feel, performance, balance and save safety in Unity | **Pilot** | Used on one single-player project. Not benchmarked |
| [`shenetic-skill-router`](core/skill-router/SKILL.md) | Pick the smallest relevant skill from `registry.json` | **Pilot** | Written and inspected only. No benchmark |

**Validated** skills (backed by a reproducible benchmark): none yet.

**Planned, not written:** software engineering, web development, mobile development, creative production, data engineering, cybersecurity, infrastructure, business. There are no files for these.

## Install a skill

A skill is a folder containing `SKILL.md`. Clone this repository, then copy the skill folder into your agent's skills directory. **Name the copied folder after the skill** (`shenetic-ai-playtesting`), which differs from the folder name here.

| Agent | All your projects | One project |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |
| [Codex](https://developers.openai.com/codex/skills) | `~/.agents/skills/` | `.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/` or `~/.agents/skills/` | `.gemini/skills/` or `.agents/skills/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `.agents/skills/` |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/` or `~/.agents/skills/` | `.cursor/skills/` or `.agents/skills/` |

These paths come from each product's documentation as of January 2027. Codex, Claude Code and Antigravity listed the linked skills on Windows and macOS, and Gemini CLI on macOS. Cursor is untested.

To link every skill at once from a checkout: `python scripts/link_skills.py` shows what it would do, and `--apply` does it. It never replaces a real folder.

Example for Claude Code, in bash:

```bash
git clone https://github.com/Yunlong2601/shenetic-agent-skills.git
mkdir -p ~/.claude/skills
cp -r shenetic-agent-skills/skills/game-development/ai-playtesting ~/.claude/skills/shenetic-ai-playtesting
```

The same in PowerShell:

```powershell
git clone https://github.com/Yunlong2601/shenetic-agent-skills.git
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse shenetic-agent-skills/skills/game-development/ai-playtesting "$HOME/.claude/skills/shenetic-ai-playtesting"
```

For another agent, change the destination using the table. For an agent without skill support, point its instruction file at the `SKILL.md` you want ([adapter notes](agent-adapters/README.md)).

The router expects `registry.json` and the skill paths from this repository, so use it from a clone instead of copying its folder alone.

## Rules for using and changing skills

- Your project's own instructions and permissions come before any skill.
- This repository is publicly readable. Keep company-private information, client details, secrets, logs, builds, saves and private data in the project, not here.
- Use a [release](RELEASING.md), not `main`. Devices follow the approved `stable` version.
- One project at a time: see [project isolation](core/PROJECT-ISOLATION.md).
- New skills follow the [template](templates/SKILL-TEMPLATE.md) and [quality standard](core/QUALITY-STANDARD.md): provenance, limitations and evidence are required.
- Skills from elsewhere go through the [external skill intake process](core/EXTERNAL-SKILL-INTAKE.md).

`python scripts/validate.py` checks metadata, links, duplicated text and unsafe content such as credentials or personal paths. It cannot tell whether a skill works or whether two skills disagree; that needs review and [benchmarks](benchmarks/README.md).

## Sources

The playtesting skill is an original synthesis. The projects that informed it are listed in [SOURCES.md](skills/game-development/ai-playtesting/SOURCES.md).

## Licence

None. Normal copyright applies.
