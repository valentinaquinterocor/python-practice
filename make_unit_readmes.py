#!/usr/bin/env python3
"""Generate a README.md for every Unit-XX folder in the Python practice repo.

Run it from the repository root (or pass the root folder as the argument):

    python3 make_unit_readmes.py
    python3 make_unit_readmes.py /path/to/python-practice

Each problem is a file Unit-UU/Chapter-CC/UU-CC-QQ.md (a project can have a
two-part ID, like Unit-01/Chapter-03/01-03.md). Its title is taken from the
first heading of that file, for example:

    # Unit 4 Chapter 1 Question 1 - Inventory Tracker
    # Unit 1 Lesson 3 - Madlibs

The script also fixes the numbers in that heading so they match the file
name, changes "Lesson" to "Chapter", and keeps the title. For example, in
01-04-05.md

    # Unit 1 Lesson 4 Question 6 - The Ancient Vault

becomes "# Unit 1 Chapter 4 Question 5 - The Ancient Vault". A two-part ID
like 01-03 gets no "Question" number. A heading that does not start with
"Unit N Lesson N" or "Unit N Chapter N" is left alone. Only the heading line
changes; the rest of the file is not touched.

Re-run the script after adding or renaming problems. The problem tables are
rewritten every run, so do not edit them by hand. These parts of an existing
unit README are kept:

- Chapter titles. To name a chapter, change its heading in the unit README to
  "## Chapter 4 - While Loops".
- The text between the "# Unit N Overview" heading and the first chapter.
- Every section after the chapters that is not a chapter, such as "## Notes".
- A title typed into a table row, but only for a problem whose own heading
  has no title (like "# Unit 1 Lesson 6 Question 1"). Otherwise the heading
  wins, so fix titles in the problem file.

A problem that has a tests/UU-CC-QQ folder but no .md file is listed without
a link.
"""

import re
import sys
from pathlib import Path

# Optional starting titles, keyed by "UU-CC". They are only used for a chapter
# whose heading in the existing README has no title yet. Example:
#     "01-01": "Input and output",
CHAPTER_TITLES = {
}

DEFAULT_INTRO = (
    "Each row links to the problem statement. "
    "IDs follow `Unit-Chapter-Question`."
)

UNIT_RE = re.compile(r"^Unit-(\d+)$")
CHAPTER_RE = re.compile(r"^Chapter-(\d+)$")
PROBLEM_RE = re.compile(r"^(\d+)-(\d+)(?:-(\d+))?\.md$")
TEST_ID_RE = re.compile(r"^(\d+)-(\d+)-(\d+)$")
HEADING_RE = re.compile(r"^#\s+(.+?)\s*$")
TITLE_RE = re.compile(
    r"^Unit\s+(\d+)\s+(?:Lesson|Chapter)\s+(\d+)"
    r"(?:\s+Question\s+(\d+))?\s*(?:[-–—:]\s*(.*?))?\s*$"
)
NUMBERS_RE = re.compile(
    r"^(#\s+)Unit\s+(\d+)\s+(Lesson|Chapter)\s+(\d+)(?:\s+Question\s+(\d+))?"
)
CHAPTER_HEADING_RE = re.compile(
    r"^##\s+Chapter\s+(\d+)\s*(?:[-–—:]\s*(.*?))?\s*$"
)
ROW_RE = re.compile(
    r"^\|\s*(?:\[(\d+(?:-\d+)+)\]\([^)]*\)|(\d+(?:-\d+)+))\s*\|\s*(.*?)\s*\|\s*$"
)


def numbered_dirs(parent, pattern):
    """Return (number, path) for child folders matching pattern, in order."""
    found = []
    for child in parent.iterdir():
        match = pattern.match(child.name)
        if child.is_dir() and match:
            found.append((int(match.group(1)), child))
    return sorted(found)


def to_key(groups):
    """Turn regex groups like ("01", "03", None) into (1, 3, 0)."""
    return tuple(int(g) if g else 0 for g in groups)


def read_heading(md_path):
    """Return (title, numbers) from the first heading of a problem file.

    title is None if there is no heading, or if the heading is only
    "Unit N Chapter N Question N" with nothing after it. numbers is the
    (unit, chapter, question) the heading names, or None if it names none.
    """
    with open(md_path, encoding="utf-8-sig") as f:
        for line in f:
            heading = HEADING_RE.match(line)
            if heading:
                text = heading.group(1)
                parts = TITLE_RE.match(text)
                if not parts:
                    return text, None
                title = parts.group(4) or None
                return title, to_key(parts.groups()[:3])
    return None, None


def fix_heading(md_path, key):
    """Make the first heading say "Unit U Chapter C Question Q" for key.

    "Lesson" in the heading becomes "Chapter".

    Returns (old heading, new heading) if the file was changed, else None.
    Line endings and everything outside the numbers are kept as they were.
    """
    with open(md_path, encoding="utf-8", newline="") as f:
        lines = f.readlines()

    for i, line in enumerate(lines):
        bom = "﻿" if line.startswith("﻿") else ""
        body = line[len(bom):]
        if not HEADING_RE.match(body.rstrip("\r\n")):
            continue
        match = NUMBERS_RE.match(body)
        if not match:
            return None
        unit, chapter, question = key
        numbers = f"Unit {unit} Chapter {chapter}"
        if question:
            numbers += f" Question {question}"
        new_body = match.group(1) + numbers + body[match.end():]
        if new_body == body:
            return None
        lines[i] = bom + new_body
        with open(md_path, "w", encoding="utf-8", newline="") as f:
            f.writelines(lines)
        return body.strip(), new_body.strip()
    return None


def read_existing(readme_path):
    """Return the parts of an existing unit README that should be kept.

    Returns (intro lines, {chapter: title}, {problem id: title}, footer
    lines). Everything is empty if there is no README yet.
    """
    intro, footer = [], []
    chapter_titles, row_titles = {}, {}
    if not readme_path.is_file():
        return intro, chapter_titles, row_titles, footer

    section = "top"
    with open(readme_path, encoding="utf-8-sig") as f:
        for raw in f:
            line = raw.rstrip("\n").rstrip("\r")
            if section == "footer":
                footer.append(line)
                continue
            if line.startswith("## "):
                chapter = CHAPTER_HEADING_RE.match(line)
                if chapter:
                    section = "chapters"
                    if chapter.group(2):
                        chapter_titles[int(chapter.group(1))] = chapter.group(2)
                else:
                    section = "footer"
                    footer.append(line)
                continue
            if section == "top":
                if not line.startswith("# "):
                    intro.append(line)
                continue
            row = ROW_RE.match(line)
            if row and row.group(3):
                row_titles[row.group(1) or row.group(2)] = row.group(3)

    return strip_blank(intro), chapter_titles, row_titles, strip_blank(footer)


def strip_blank(lines):
    """Remove blank lines from both ends of a list of lines."""
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def render_table(rows):
    """Render (problem, title) rows as an aligned two-column Markdown table."""
    head = ("Problem", "Title")
    w_link = max([len(head[0])] + [len(link) for link, _ in rows])
    w_title = max([len(head[1])] + [len(title) for _, title in rows])
    lines = [
        f"| {head[0].ljust(w_link)} | {head[1].ljust(w_title)} |",
        f"| {'-' * w_link} | {'-' * w_title} |",
    ]
    for link, title in rows:
        lines.append(f"| {link.ljust(w_link)} | {title.ljust(w_title)} |")
    return lines


def tests_only_ids(root):
    """Return {(unit, chapter): [(key, id)]} for test folders, by chapter."""
    found = {}
    tests_dir = root / "tests"
    if not tests_dir.is_dir():
        return found
    for child in tests_dir.iterdir():
        match = TEST_ID_RE.match(child.name)
        if child.is_dir() and match:
            key = to_key(match.groups())
            found.setdefault(key[:2], []).append((key, child.name))
    return found


def build_unit_readme(unit_num, unit_dir, test_ids, warnings, fixed):
    """Return (README text, chapter titles kept) for one unit.

    Headings fixed by fix_heading are added to fixed as (path, old, new).

    The text is None if the unit has no problems.
    """
    intro, kept_chapters, kept_rows, footer = read_existing(
        unit_dir / "README.md"
    )
    lines = [f"# Unit {unit_num} Overview", ""] + (intro or [DEFAULT_INTRO])
    problem_count = 0
    titles_kept = 0

    for chapter_num, chapter_dir in numbered_dirs(unit_dir, CHAPTER_RE):
        problems = {}
        for child in chapter_dir.iterdir():
            match = PROBLEM_RE.match(child.name)
            if child.is_file() and match:
                problems[to_key(match.groups())] = child

        if not problems and (unit_num, chapter_num) not in test_ids:
            continue

        rows = []
        for key, md_path in sorted(problems.items()):
            pid = md_path.stem
            if key[:2] != (unit_num, chapter_num):
                warnings.append(f"{md_path}: ID does not match its folder")
            else:
                change = fix_heading(md_path, key)
                if change:
                    fixed.append((md_path,) + change)
            title, _ = read_heading(md_path)
            if title is None:
                title = kept_rows.get(pid)
            else:
                title = title.replace("|", "\\|")
            if title is None:
                warnings.append(f"{md_path}: heading has no title, using the ID")
                title = pid
            href = f"{chapter_dir.name}/{md_path.name}"
            rows.append((key, f"[{pid}]({href})", title))

        for key, pid in test_ids.get((unit_num, chapter_num), []):
            if key in problems:
                continue
            warnings.append(f"tests/{pid}: has tests but no {pid}.md, not linked")
            rows.append((key, pid, kept_rows.get(pid, pid)))

        rows.sort()
        key = f"{unit_num:02d}-{chapter_num:02d}"
        heading = f"## Chapter {chapter_num}"
        if chapter_num in kept_chapters:
            heading += f" - {kept_chapters[chapter_num]}"
            titles_kept += 1
        elif key in CHAPTER_TITLES:
            heading += f" - {CHAPTER_TITLES[key]}"
        table = render_table([(link, title) for _, link, title in rows])
        lines += ["", heading, ""] + table
        problem_count += len(rows)

    if problem_count == 0:
        return None, 0
    if footer:
        lines += [""] + footer
    return "\n".join(lines) + "\n", titles_kept


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")

    units = numbered_dirs(root, UNIT_RE)
    if not units:
        sys.exit(f"No Unit-XX folders found in {root}")

    test_ids = tests_only_ids(root)
    warnings = []
    fixed = []
    for unit_num, unit_dir in units:
        text, titles_kept = build_unit_readme(
            unit_num, unit_dir, test_ids, warnings, fixed
        )
        if text is None:
            print(f"{unit_dir.name}: no problems found, no README written")
            continue
        with open(unit_dir / "README.md", "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(text)
        note = ""
        if titles_kept:
            plural = "" if titles_kept == 1 else "s"
            note = f" (kept {titles_kept} chapter title{plural})"
        print(f"{unit_dir.name}/README.md written{note}")

    for md_path, old, new in fixed:
        print(f"Fixed heading in {md_path.relative_to(root)}:")
        print(f"    was: {old}")
        print(f"    now: {new}")

    for warning in warnings:
        print(f"WARNING: {warning}")


if __name__ == "__main__":
    main()
