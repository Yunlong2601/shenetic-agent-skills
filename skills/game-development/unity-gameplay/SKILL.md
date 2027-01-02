---
name: shenetic-unity-gameplay
description: Patterns and checks for building, tuning or optimising gameplay in a Unity project (combat feel, performance, world systems, balance, save safety). Use before changing how a Unity game plays. Not for Unity API how-to questions. If the project has its own skill for this, use that instead.
version: 0.1.0
---
# Unity gameplay

Read the project's rules, Unity version, render pipeline and installed packages first. Use what is there; add a package or change architecture only with approval. For API questions, use Unity's own documentation or skill.

## Combat feel
- Remember an input pressed slightly early and fire it when possible. About 0.25 s is a starting point.
- Judge hits fairly against what the player saw, with a small tolerance.
- Land flash, damage number, sound and hit-stop on the same moment. Heavy enemy attacks get a clear warning first.
- Enemies that cannot reach the player give up and reset.

## Performance
- Measure, change one thing, measure the same scene again. Report frame time and allocations before and after, under real load. No numbers, no claim.
- Pool frequently spawned objects and avoid per-frame allocations in hot loops.
- Under pressure, drop decoration first, never hit feedback or warnings.
- Sleep what is far away, then let it catch up when seen.

## World and data
- Keep game rules in plain C# without engine references, so they can be tested quickly.
- Place content from data or editor tools, so people can still see and adjust it in the editor.
- Tag surfaces by material once; drive footsteps, ripples and weather marks from that tag.
- Drive seasons and time from the game's calendar, not the computer clock.

## Balance
Set a target time-to-kill for each tier. Simulate with the real game constants, then confirm by playing. Do not hide difficulty changes from the owner, and ask before changing approved numbers.

## Safety
- Old saves must load. Test migrations with real old files, and never overwrite a newer or damaged save.
- One agent and one Unity editor per project copy. Close only processes you started.
- Never weaken or skip a test to get a pass.

## Done when
- [ ] The project's own test gate passed, with counts reported.
- [ ] The change was seen in a running build, with captures.
- [ ] Performance claims have before and after numbers.
- [ ] Anything not checked, such as sound or feel, is stated.

## Evidence and limits
Pilot. Drawn from Shenetic's own Unity project notes and lessons from public developer videos, restated in our own words. Figures are starting points. Not benchmarked, and used so far on one single-player project; multiplayer is not covered.
