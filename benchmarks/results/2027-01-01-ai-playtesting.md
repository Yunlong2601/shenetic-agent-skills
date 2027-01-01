# ai-playtesting 1.0.0: one trial pair, 2027-01-01

Task: a new player's route through the menus and map of one Unity game, without combat. Two fresh agent sessions, same route and a limit of 30 game tool calls.

| | Without skill | With skill |
| --- | --- | --- |
| Route completed | Yes | Yes |
| Findings reported | 13 | 10 |
| Found by both | 6 | 6 |
| Verified findings, false alarms | N/A | N/A |
| Tokens | 135,733 | 128,966 |
| Game tool calls | 24 | 25 |
| Time | 87 s | 90 s |

Result: no benefit shown. One run per side cannot settle it. The run with the skill was not allowed to write files, so its evidence and report steps were not tested. Findings were not checked against the game's code. The skill stays a pilot.
