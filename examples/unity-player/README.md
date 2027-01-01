# Unity player launcher (example)

Prepares a disposable run folder for a playtest of a packaged Unity player: fresh saves, a log path, a `run.json` with the executable's SHA256, and a copy of the report template. By default it only prepares. Add `-Launch` to start the player.

```powershell
./start-playtest.ps1 -ProjectRoot C:\path\to\project -ExePath Builds/Game.exe -Label build42
```

Run folders are created under `<ProjectRoot>/test-recordings/`.

**Your game must support these switches.** The script passes `-saves <folder>`, and in `-Mode ScriptedTitle` also `-shot <file>`. Both are custom switches the game has to implement; Unity does not provide them. Without `-saves`, the game will use its real save files, so do not use `-Launch` until you have checked this.

Status: adapted from a project-specific launcher that was smoke tested there. This generic version has not launched a real player.
