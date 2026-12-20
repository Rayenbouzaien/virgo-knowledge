#!/usr/bin/env python3
"""Deterministic consistency checks for the VIRGO Obsidian knowledge vault.

Only machine-readable state markers are auto-corrected. Natural-language
contradictions and broken links are reported, never guessed or rewritten.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / ".knowledge-lint.json"
MARKER_RE = re.compile(r"^<!-- knowledge-state: (.*?) -->$", re.MULTILINE)
WIKI_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def norm(path: Path) -> str:
    return path.as_posix().casefold()


def load_config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def markdown_files():
    return sorted(p for p in ROOT.rglob("*.md")
                  if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
                  and ".git" not in p.parts)


def state_marker(values):
    return "<!-- knowledge-state: " + "; ".join(
        f"{key}={value}" for key, value in values.items()
    ) + " -->"


def resolve_wikilink(source: Path, raw: str, all_files: list[Path]):
    target = unquote(raw.split("|", 1)[0].split("#", 1)[0].strip())
    if not target:
        return None
    candidate = Path(target)
    attempts = []
    if candidate.suffix.lower() != ".md":
        candidate = candidate.with_suffix(".md")
    if candidate.is_absolute():
        attempts.append(ROOT / candidate.relative_to("/"))
    else:
        attempts.extend([source.parent / candidate, ROOT / candidate])
    file_map = {norm(p.relative_to(ROOT)): p for p in all_files}
    for item in attempts:
        try:
            key = norm(item.resolve().relative_to(ROOT.resolve()))
        except (ValueError, OSError):
            continue
        if key in file_map:
            return file_map[key]
    # Obsidian resolves basename-only links vault-wide; accept only unique matches.
    if "/" not in target:
        matches = [p for p in all_files
                   if p.stem.casefold() == Path(target).stem.casefold()]
        if len(matches) == 1:
            return matches[0]
    return None


def resolve_markdown_link(source: Path, raw: str):
    target = unquote(raw.strip().split("#", 1)[0])
    if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
        return True
    path = (source.parent / target).resolve()
    try:
        path.relative_to(ROOT.resolve())
    except ValueError:
        return False
    return path.exists()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fix", action="store_true",
                        help="repair only deterministic knowledge-state markers")
    args = parser.parse_args()
    config = load_config()
    files = markdown_files()
    issues = []
    fixed = []

    # State markers are the machine-readable source of truth for current project state.
    for rel, expected in config.get("state_markers", {}).items():
        path = ROOT / rel
        if not path.is_file():
            issues.append(("ERROR", "K001", rel, "Configured state document is missing"))
            continue
        text = path.read_text(encoding="utf-8")
        matches = list(MARKER_RE.finditer(text))
        wanted = state_marker(expected)
        if len(matches) == 1 and matches[0].group(0) == wanted:
            continue
        if args.fix:
            if matches:
                first = matches[0]
                text = text[:first.start()] + wanted + text[first.end():]
                # Remove duplicate state markers after replacing the first.
                text = MARKER_RE.sub(lambda m: wanted if m.start() == first.start() else "", text)
            else:
                lines = text.splitlines(keepends=True)
                insert_at = 1 if lines and lines[0].startswith("# ") else 0
                lines.insert(insert_at, wanted + "\n")
                text = "".join(lines)
            path.write_text(text, encoding="utf-8")
            fixed.append((rel, "state marker synchronized"))
        else:
            issues.append(("ERROR", "K002", rel,
                           f"Expected exactly one canonical marker: {wanted}; found {len(matches)}"))

    # Validate Obsidian links and ordinary relative Markdown links.
    for path in files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        for match in WIKI_RE.finditer(text):
            raw = match.group(1)
            if resolve_wikilink(path, raw, files) is None:
                issues.append(("ERROR", "K010", rel, f"Broken or ambiguous Obsidian link: [[{raw}]]"))
        for match in MD_LINK_RE.finditer(text):
            raw = match.group(1).strip().strip("<>")
            if not resolve_markdown_link(path, raw):
                issues.append(("ERROR", "K011", rel, f"Broken or escaping relative Markdown link: ({raw})"))

        headings = [h.strip().casefold() for h in HEADING_RE.findall(text)]
        seen = set()
        for heading in headings:
            if heading in seen:
                issues.append(("WARN", "K020", rel, f"Duplicate heading text: {heading}"))
            seen.add(heading)

    # Contradiction guard: machine-readable state markers must not disagree with policy.
    expected_map = config.get("state_markers", {})
    for rel, expected in expected_map.items():
        path = ROOT / rel
        if not path.exists():
            continue
        markers = MARKER_RE.findall(path.read_text(encoding="utf-8"))
        if len(markers) != 1:
            continue
        parsed = dict(re.findall(r"([a-z_]+)=([a-z0-9_-]+)", markers[0]))
        if parsed != expected:
            issues.append(("ERROR", "K030", rel, "Current-state marker contradicts the canonical registry"))

    errors = sum(level == "ERROR" for level, *_ in issues)
    warnings = sum(level == "WARN" for level, *_ in issues)
    print(f"VIRGO knowledge lint: {errors} error(s), {warnings} warning(s), {len(fixed)} repair(s)")
    for level, code, rel, message in issues:
        print(f"{level} {code} {rel}: {message}")
    for rel, message in fixed:
        print(f"FIXED {rel}: {message}")

    summary_path = Path(__.environ["GITHUB_STEP_SUMMARY"]) if "GITHUB_STEP_SUMMARY" in __import__("os").environ else None
    if summary_path:
        lines = ["## VIRGO knowledge lint", f"- Errors: **{errors}**",
                 f"- Warnings: **{warnings}**", f"- Auto-repairs: **{len(fixed)}**", ""]
        lines += [f"- **{level} {code}** `{rel}`: {message}"
                  for level, code, rel, message in issues]
        lines += [f"- **FIXED** `{rel}`: {message}" for rel, message in fixed]
        summary_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
