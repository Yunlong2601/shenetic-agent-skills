#!/usr/bin/env python3
"""Check the skill library. Standard library only; reads files, runs nothing from them.

Usage: python scripts/validate.py [library_root]
Exit code 0 = no errors. Warnings do not fail the run.
It cannot tell whether two skills give contradictory advice, or whether a skill works.
"""
import json
import re
import sys
from pathlib import Path

MAX_SKILL_CHARS = 6000
MAX_DESCRIPTION = 500
DUPLICATE_WORDS = 12
DUPLICATE_LIMIT = 0.05
SEMVER = re.compile(r"\d+\.\d+\.\d+")
TEXT = {".md", ".json", ".py", ".ps1", ".sh", ".yml", ".yaml", ".txt", ""}

UNSAFE = {
    "possible credential": re.compile(
        r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}"
        r"|-----BEGIN [A-Z ]*PRIVATE KEY|(?i:(?:password|api[_-]?key|secret|token)\s*[:=]\s*[\"'][^\"'\s]{8,}[\"'])"),
    "personal folder path": re.compile(r"(?i:[a-z]:[\\/]+users[\\/]+(?!you\b|name\b|<)\w+)|/Users/(?!you\b|name\b|<)\w+|/home/(?!you\b|name\b|<)\w+"),
    "email address": re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com|example\.)[\w-]+\.[A-Za-z]{2,}"),
    "private network address": re.compile(
        r"\b(?:10\.\d+|192\.168|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d+\.\d+\b"),
    "hidden text character": re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff\U000e0000-\U000e007f]"),
    "downloads and runs code": re.compile(
        r"(?i:(?:curl|wget)[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\biex\b|invoke-expression|-encodedcommand)"),
}


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    return dict(line.split(":", 1) for line in match.group(1).splitlines() if re.match(r"[\w-]+:", line))


def shingles(text):
    words = re.findall(r"\w+", text.lower())
    return {tuple(words[i:i + DUPLICATE_WORDS]) for i in range(len(words) - DUPLICATE_WORDS + 1)}


def validate(root):
    root = Path(root).resolve()
    errors, warnings = [], []

    def inside(relative):
        if not isinstance(relative, str) or "\\" in relative or Path(relative).is_absolute():
            return None
        path = (root / relative).resolve()
        return path if path.is_relative_to(root) and path.is_file() else None

    try:
        registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))
        skills = registry["skills"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        return [f"registry.json cannot be read: {error!r}"], warnings

    if registry.get("schemaVersion") != 1:
        errors.append("registry.json: unsupported schemaVersion")
    if not inside(registry.get("router")):
        errors.append("registry.json: router file is missing")
    version = str(registry.get("libraryVersion"))
    changelog = root / "CHANGELOG.md"
    newest = re.search(r"^## (\S+)", changelog.read_text(encoding="utf-8"), re.M) if changelog.is_file() else None
    if not SEMVER.fullmatch(version) or not newest or newest.group(1) != version:
        errors.append(f"libraryVersion {version} is not the newest CHANGELOG entry")

    ids, triggers, registered, bodies = set(), {}, set(), {}
    for skill in skills:
        sid = str(skill.get("id"))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sid) or len(sid) > 64:
            errors.append(f"{sid}: invalid id")
        if sid in ids:
            errors.append(f"{sid}: duplicate id")
        ids.add(sid)
        if skill.get("status") not in ("pilot", "validated", "retired"):
            errors.append(f"{sid}: invalid status")
        if skill.get("status") == "validated" and not inside(skill.get("evidence")):
            errors.append(f"{sid}: validated needs an evidence file")
        if not skill.get("triggers") or not skill.get("exclusions"):
            errors.append(f"{sid}: needs triggers and exclusions")
        for trigger in skill.get("triggers", []):
            other = triggers.setdefault(trigger.lower(), sid)
            if other != sid:
                errors.append(f"{sid}: trigger '{trigger}' is already used by {other}")
        for reference in skill.get("references", []):
            if not inside(reference):
                errors.append(f"{sid}: missing reference {reference}")
        path = inside(skill.get("path"))
        if not path or path.name != "SKILL.md":
            errors.append(f"{sid}: missing or unsafe path {skill.get('path')}")
            continue
        registered.add(path)
        text = path.read_text(encoding="utf-8")
        meta = frontmatter(text)
        if meta is None:
            errors.append(f"{sid}: SKILL.md has no frontmatter")
            continue
        if meta.get("name", "").strip() != sid:
            errors.append(f"{sid}: name in SKILL.md does not match")
        if not SEMVER.fullmatch(str(skill.get("version"))) or meta.get("version", "").strip() != skill.get("version"):
            errors.append(f"{sid}: version is invalid or does not match SKILL.md")
        description = meta.get("description", "").strip()
        if not 40 <= len(description) <= MAX_DESCRIPTION:
            errors.append(f"{sid}: description must be 40 to {MAX_DESCRIPTION} characters")
        if len(text) > MAX_SKILL_CHARS:
            errors.append(f"{sid}: SKILL.md is over {MAX_SKILL_CHARS} characters; move detail to a reference file")
        bodies[sid] = shingles(text)

    for folder in ("skills", "core"):
        for path in (root / folder).rglob("SKILL.md"):
            if path.resolve() not in registered:
                errors.append(f"{path.relative_to(root).as_posix()}: not in registry.json")

    names = sorted(bodies)
    for index, first in enumerate(names):
        for second in names[index + 1:]:
            smaller = min(len(bodies[first]), len(bodies[second])) or 1
            share = len(bodies[first] & bodies[second]) / smaller
            if share > DUPLICATE_LIMIT:
                errors.append(f"{first} and {second} share {share:.0%} of their text")

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if relative.parts[0] == ".git" or "__pycache__" in relative.parts:
            continue
        if path.is_symlink():
            errors.append(f"{relative.as_posix()}: links are not allowed")
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() not in TEXT:
            errors.append(f"{relative.as_posix()}: file type is not allowed")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{relative.as_posix()}: not UTF-8 text")
            continue
        if relative.as_posix() not in ("scripts/validate.py", "tests/test_validate.py"):
            for label, pattern in UNSAFE.items():
                for match in pattern.finditer(text):
                    line = text.count("\n", 0, match.start()) + 1
                    errors.append(f"{relative.as_posix()}:{line}: {label}")
        if relative.parts[0] in ("skills", "core") and path.suffix.lower() in (".py", ".ps1", ".sh"):
            warnings.append(f"{relative.as_posix()}: script inside a skill; review it by hand")
        if path.suffix.lower() == ".md":
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if not re.match(r"[a-z]+:|#", target) and not (path.parent / target.split("#")[0]).exists():
                    errors.append(f"{relative.as_posix()}: broken link {target}")
    return errors, warnings


if __name__ == "__main__":
    found, notes = validate(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    for note in notes:
        print("WARNING", note)
    for problem in found:
        print("ERROR", problem)
    print("FAIL" if found else "PASS", f"({len(found)} errors, {len(notes)} warnings)")
    sys.exit(bool(found))
