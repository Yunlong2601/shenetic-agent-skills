---
name: shenetic-game-vfx
description: Build, change or review game visual effects (attacks, spells, ultimates, impacts, auras, ground patterns, trails) so they read clearly and sit in the scene. Use also to fix effects that look blurry, flat, washed out, weak or pasted on. Any engine. If the project has its own skill for this, use that instead.
version: 0.1.0
---
# Game VFX

Not for UI animation or for drawing the source art. The project's art style, tools and frame budget come first.

## Before building
Check the actual renderer, camera angle, lighting type, whether scene depth can be read and its cost, and which tween or timeline tools are installed. Do not apply a 2D recipe to a 3D renderer or the reverse. Reuse existing shaders and pools.

## Five rules
1. **Shapes are art, particles are garnish.** Anything with a recognisable outline (rune, crescent, leaf, ink stroke) is a transparent texture or a mesh. Particles are for sparks, dust and debris.
2. **Give the main effect real form.** In a 3D scene, use a ring, tube, fan or ribbon with depth testing, so part passes in front of the character and part behind. Move the surface with UV scroll or texture animation. Small sparks may face the camera. In a pure 2D renderer, split the effect into front and back layers.
3. **One bright thing at a time.** One focal layer gets full brightness. Start supporting layers at about a quarter to a third of it. Use alpha blending for large areas and additive only for the small core.
4. **Match scene response to weight.** Frequent light effects get a local light or ground mark. Only rare heavy ones change the whole scene's colour or exposure, and they must blend back fully, including when interrupted.
5. **Four beats, not one speed.** Gather, burst, brief hit-stop, slow fade, each with its own easing. Prefer freezing only attacker and target; if global time changes, always restore it.

## Check in the running game
- [ ] Readable from the game camera, on the brightest and darkest backgrounds, during busy combat.
- [ ] Danger warnings and hit feedback stay visible under the effect.
- [ ] Front and back overlap is correct from the game camera.
- [ ] Time, lighting and post-processing return to normal after finishing, cancelling, and a scene change.
- [ ] Spawned objects are pooled; frame time measured under combat load, before and after.
- [ ] Captures of all four beats from the running game. A texture or editor view is not proof.

## Evidence and limits
Pilot. Rules come from Shenetic's VFX notes, based on a public video by CrazyAllen (Douyin 7723981223731829157), restated in our own words; none of that author's art or prompt text is included. Brightness figures are starting points, not measurements.
