"""Rebuilds the "What's New" page data from the game's CHANGELOG.md.

Run from the repository folder:   py _tools/update_whats_new.py
If the changelog is somewhere else: py _tools/update_whats_new.py "path/to/CHANGELOG.md"

The changelog is only read, never changed. Every "## Alpha V<version> (<date>)" section becomes one
version on the website; a section headed "(not released yet)" is skipped until it gets a date. Entries with a web link, email address or file-sharing service are left out
(the website is public) and listed on screen.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

DEFAULT_CHANGELOG = Path("E:/Unreal Projects/ArcadiaUnearthed/CHANGELOG.md")      # project moved to E: 2026-12-22
OUTPUT = Path(__file__).resolve().parent.parent / "_data" / "unearthed_versions.json"
HIGHLIGHTS = 3  # how many changes of the newest version the game page shows

VERSION_HEADING = re.compile(r"^## (Alpha|Beta)? ?V(\d+(?:\.\d+)+)([a-z]?) \((\d{4}-\d{2}-\d{2})\)$", re.I)
UNRELEASED = re.compile(r"\((?:not released|unreleased|in progress)", re.I)
PRIVATE = re.compile(
    r"https?://|www\.|[\w.+-]+@[\w-]+\.\w+|google drive|onedrive|dropbox|\bgist\b|cloudflare|\b[\w-]+\.(?:com|net|org|io|gg)\b", re.I
)


def split_entries(lines):
    """Groups lines into entries: a bullet (or paragraph) together with the lines that continue it."""
    entries = []
    for line in lines:
        starts_new = not line.strip() or re.match(r"\s*([-*+]|\d+\.|#+)\s", line)
        if starts_new or not entries or not entries[-1].strip() or entries[-1].startswith("#"):
            entries.append(line)
        else:
            entries[-1] += "\n" + line
    return entries


def read_versions(text):
    sections = []
    for number, line in enumerate(text.splitlines(), 1):
        line = line.rstrip()
        if line.startswith("## "):
            if UNRELEASED.search(line):  # a version still being made: left off the website until it has a date
                sections.append(None)
                continue
            match = VERSION_HEADING.match(line)
            if not match:
                sys.exit(f'Stopped, nothing changed. Line {number} is not like "## Alpha V0.0.0.6b (2026-12-17)":\n  {line}')
            stage, numbers, letter, day = match.groups()
            try:
                date.fromisoformat(day)
            except ValueError:
                sys.exit(f"Stopped, nothing changed. Line {number} has a date that does not exist: {day}")
            name = line[3:line.rindex(" (")]
            order = (tuple(int(n) for n in numbers.split(".")), letter.lower())
            sections.append({"name": name, "date": day, "order": order, "lines": []})
        elif sections and sections[-1] is not None:  # text above the first version is a note for the developers
            sections[-1]["lines"].append(line)

    sections = [s for s in sections if s is not None]
    versions, notes = [], []
    for section in sections:
        kept = []
        for entry in split_entries(section["lines"]):
            if PRIVATE.search(entry):
                notes.append(f"Left out of {section['name']} (looks private): {entry.strip()}")
            else:
                kept.append(entry)
        bullets = [" ".join(e[2:].split()) for e in kept if re.match(r"[-*+] ", e)]
        if not bullets:
            notes.append(f"{section['name']} has no changes listed.")
        versions.append({
            "name": section["name"],
            "id": re.sub(r"[^a-z0-9]+", "-", section["name"].lower()).strip("-"),
            "date": section["date"],
            "change_count": len(bullets),
            "highlights": bullets[:HIGHLIGHTS],
            "changes": "\n".join(kept).strip(),
        })

    if not versions:
        sys.exit("Stopped, nothing changed. No versions found in the changelog.")
    if len({v["id"] for v in versions}) != len(versions):
        sys.exit("Stopped, nothing changed. The same version is in the changelog twice.")
    orders = [s["order"] for s in sections]
    if orders != sorted(orders, reverse=True):
        notes.append("The versions are not newest first. The top one is shown as the latest.")
    return versions, notes


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CHANGELOG
    if not source.is_file():
        sys.exit(f"Stopped, nothing changed. Changelog not found: {source}")
    versions, notes = read_versions(source.read_text(encoding="utf-8-sig"))
    OUTPUT.write_text(json.dumps(versions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Done: {len(versions)} versions, the latest is {versions[0]['name']}.")
    for note in notes:
        print("Note:", note)


if __name__ == "__main__":
    main()
