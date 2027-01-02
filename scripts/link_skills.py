#!/usr/bin/env python3
"""Link this checkout's skills into the agents' skill folders. Standard library only.

Usage: python scripts/link_skills.py [--apply] [--home DIR]
Without --apply it only reports. It never replaces a real folder or another library's link.
"""
import argparse
import json
import os
from pathlib import Path

FOLDERS = (".agents/skills", ".claude/skills", ".gemini/config/skills")
ROOT = Path(__file__).resolve().parent.parent


def is_link(path):
    # readlink also recognises Windows junctions on Python versions without os.path.isjunction
    try:
        os.readlink(path)
        return True
    except OSError:
        return False


def remove_link(path):
    path.unlink() if path.is_symlink() else os.rmdir(path)  # removes the link, never its target


def make_link(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(target), str(path))
    else:
        path.symlink_to(target, target_is_directory=True)


def sync(home, apply):
    skills = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["skills"]
    wanted = {s["id"]: (ROOT / s["path"]).parent for s in skills
              if s["path"].startswith("skills/") and s["status"] != "retired"}
    results = []
    for folder in FOLDERS:
        base = Path(home) / folder
        for name, target in sorted(wanted.items()):
            path = base / name
            state = "missing"
            if is_link(path):
                current = Path(os.path.realpath(path))
                if current == target.resolve():
                    state = "ok"
                elif any(part.startswith("shenetic-agent-skills") for part in current.parts):
                    state = "other copy"
                else:
                    state = "left alone (link to something else)"
            elif path.exists():
                state = "left alone (real folder)"
            if apply and state in ("missing", "other copy"):
                if state == "other copy":
                    remove_link(path)
                make_link(path, target)
                state = "linked"
            results.append((f"{folder}/{name}", state))
        if base.is_dir():
            for path in sorted(base.iterdir()):
                if path.name not in wanted and is_link(path) and ROOT in Path(os.path.realpath(path)).parents:
                    results.append((f"{folder}/{path.name}", "extra: not in this version"))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--home", default=Path.home())
    options = parser.parse_args()
    for where, state in sync(options.home, options.apply):
        print(f"{state:12} {where}")
