#!/usr/bin/env python3
"""Small standard-library checker for the Longred project-development loop."""
from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path

ID_RE = re.compile(r"^##+ ([PG])(\d+)\s+[—-]\s+.+$", re.MULTILINE)
VERDICT_RE = re.compile(r"^\*\*Verdict:\*\*\s+(adopt|adapt|reject|ask)\s*$", re.MULTILINE | re.IGNORECASE)


def find_file(root: Path, name: str) -> Path | None:
    for candidate in (root / name, root / "docs" / name):
        if candidate.is_file():
            return candidate
    return None


def ids(path: Path, prefix: str) -> set[str]:
    if not path:
        return set()
    return {f"{kind}{number}" for kind, number in ID_RE.findall(path.read_text(encoding="utf-8")) if kind == prefix}


def check(root: Path) -> list[str]:
    errors: list[str] = []
    principles_path = find_file(root, "PRINCIPLES.md")
    goals_path = find_file(root, "GOALS.md")
    principles = ids(principles_path, "P") if principles_path else set()
    goals = ids(goals_path, "G") if goals_path else set()
    if not principles_path:
        errors.append("missing PRINCIPLES.md or docs/PRINCIPLES.md")
    if not goals_path:
        errors.append("missing GOALS.md or docs/GOALS.md")
    if goals_path:
        text = goals_path.read_text(encoding="utf-8")
        for field in ("Metric:", "Baseline:", "Target:", "Guardrail:", "Method:"):
            if field not in text:
                errors.append(f"GOALS.md missing {field}")
    research = sorted((root / "docs" / "research").glob("*.md")) if (root / "docs" / "research").is_dir() else []
    for note in research:
        text = note.read_text(encoding="utf-8")
        verdicts = VERDICT_RE.findall(text)
        if len(verdicts) != 1:
            errors.append(f"{note}: expected exactly one Verdict")
        for ref in re.findall(r"\b[PG]\d+\b", text):
            if ref.startswith("P") and ref not in principles:
                errors.append(f"{note}: unknown principle {ref}")
            if ref.startswith("G") and ref not in goals:
                errors.append(f"{note}: unknown goal {ref}")
    return errors


def init(root: Path) -> None:
    (root / "PRINCIPLES.md").write_text("# Project principles\n\nAdd human-approved `## P<n> — Name` decision rules.\n", encoding="utf-8")
    (root / "GOALS.md").write_text("# Project goals\n\nAdd measurable `### G<n> — Name` goals with Metric, Baseline, Target, Guardrail, and Method.\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "audit"):
        command = sub.add_parser(name)
        command.add_argument("root", type=Path)
    init_parser = sub.add_parser("init")
    init_parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if args.command == "init":
        init(args.root)
        return 0
    errors = check(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: elemental project loop is structurally valid ({date.today()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
