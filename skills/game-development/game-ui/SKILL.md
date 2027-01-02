---
name: shenetic-game-ui
description: Design, build or review game interfaces (HUD, menus, inventory, dialogue, maps, tooltips, settings) for clarity, complete states, input navigation and readability. Use for games, not websites or business apps. If the project has its own skill for this, use that instead.
version: 0.1.0
---
# Game UI

The project's art guide decides the look. This skill covers whether the interface works. Do not redesign approved art or hand-placed layouts without asking.

## Procedure
1. **Start from decisions.** List what the player must decide on this screen and what they need to see for it. Remove the rest or move it one step deeper.
2. **One name per thing.** A button, the tab it opens, the page title, quests and tutorials must use the same word. Never use one word for two systems.
3. **Show cost and consequence before commitment:** price, time, risk, and "free" when it is free. Warn about drawbacks that are preselected.
4. **Design every state that applies:** default, hover, focused, pressed, selected, disabled, locked, empty, loading, cooldown, warning. A disabled control says why when pressed or focused.
5. **Navigation.** Support every input the game ships with. Define focus order, back/cancel, and where focus returns on close. Show prompts for the device in use. Input during a transition is queued or clearly ignored, not silently lost.
6. **Layering.** Opening a full page hides or covers the HUD beneath it. Check counters, close buttons and minimaps for overlap.
7. **Readability.** Set text and target sizes for the smallest supported screen. Give text over gameplay a backing or outline. Never rely on colour alone. Respect reduced motion.

## Implementation
Use one scaling strategy and anchors, not fixed pixel positions. Update from events instead of polling every frame. Keep text and icons as separate live elements, never baked into a picture. Disable input hit-testing on decoration.

## Check in the running game
- [ ] Smallest and largest supported resolution, longest text in every shipped language, no clipping.
- [ ] Readable over the brightest, darkest and busiest scenes.
- [ ] Every screen can be opened, used and left with each supported input, with no dead ends.
- [ ] Names match across buttons, tabs, titles and quests.
- [ ] Empty, locked and error states seen, not assumed.
- [ ] Fresh captures of the running game.

## Evidence and limits
Pilot. Rewritten from Shenetic's game UI notes, which credit an earlier guide whose author was not recorded, so no text was carried over from them. Points 2, 3, 5 and 6 also reflect problems reported in one playtest. Not benchmarked.
