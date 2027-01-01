# Releases and rollback

- `main` holds reviewed work that may still be waiting for release.
- `vX.Y.Z` tags are fixed versions. Never move one.
- `stable` is the version devices load. It moves only after the owner approves that version.

Devices may check `stable` automatically. They never follow `main`.

## Release
1. Change on a branch, raise `libraryVersion`, the changed skill versions and the changelog, and open a pull request.
2. `python scripts/validate.py` and `python -m unittest discover tests` pass.
3. After merging, tag: `git tag -a vX.Y.Z -m "Library X.Y.Z"` and `git push origin vX.Y.Z`.
4. With the owner's approval for that version: `git push origin "vX.Y.Z^{commit}:refs/heads/stable"`.

Version numbers: patch for wording, minor for a new or changed skill, major when a skill is removed or an agent must be set up again.

## Update a device
```
git fetch --tags origin
git checkout --detach origin/stable
python scripts/link_skills.py --apply
```
Keep this checkout separate from the one used for editing, so unfinished edits never reach agents.

## Roll back
One device: `git checkout --detach vX.Y.Z`. Pause its automatic update first, or it will return to `stable`.

Every device: `git push --force-with-lease origin "vX.Y.Z^{commit}:refs/heads/stable"`, then update each one. Record why in the changelog. Links to skills the older version lacks stop resolving; `link_skills.py` lists leftovers when the version includes it.
