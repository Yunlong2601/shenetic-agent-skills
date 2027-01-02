# Changelog
## 0.4.0 (2027-01-02)
- New pilot skills: `shenetic-game-vfx`, `shenetic-game-ui` and `shenetic-unity-gameplay`. None is benchmarked. Each steps aside when a project has its own skill for the same job.
- External skill intake: steps for turning a video or article into a lasting lesson.
## 0.3.0 (2027-01-01)
- Automatic checks for metadata, links, duplicated text and unsafe content, with tests, run on every push and pull request.
- Releases: fixed version tags, a `stable` branch for devices, and rollback steps.
- Skill router 1.1.0: confirms the project first, and steps aside when the agent already lists skills.
- Project isolation rules, a stricter benchmark method, and the first trial result.
- `link_skills.py` links a release into each agent's skills folder.
- The playtesting and handoff skills are unchanged.
## 0.2.0 (2027-01-01)
- Added the `shenetic-ai-handoff` skill (pilot).
## 0.1.3 (2027-01-01)
- Marked as Shenetic's internal library (publicly visible, no reuse licence) and added a rule keeping company-private information out.
## 0.1.2 (2027-01-01)
- Added Antigravity install paths and a written intake process for external skills (not yet exercised).
## 0.1.1 (2027-01-01)
- First public release. README rewritten with per-agent install steps and honest status of each skill.
- Example launcher generalized: takes the executable path instead of one game's build layout.
## 0.1.0 (2027-01-01)
- Company-wide repository scaffold, routing, quality criteria, maturity registry, portable adapters and benchmark conventions.
- First pilot: consolidated AI playtesting skill with a report template and provenance.
- Runtime validation of generic skill, automated cross-agent syncing and other skill domains remain pending.
