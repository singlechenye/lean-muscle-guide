#!/usr/bin/env python3
"""Validate the Lean Muscle Guide skill structure and internal references."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_NAME = "lean-muscle-guide"
REQUIRED = [
    "SKILL.md",
    "README.md",
    "README.en.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "references/evidence.md",
    "references/health.md",
    "references/longevity.md",
    "references/nutrition.md",
    "references/office-worker.md",
    "references/tracking.md",
    "references/training.md",
]
EVIDENCE_HEADING_RE = re.compile(r"^\|\s*\*\*(E\d{2})\*\*\s*\|", re.MULTILINE)
EVIDENCE_CITATION_RE = re.compile(r"\[(E\d{2})\]")
REFERENCE_PATH_RE = re.compile(r"`(references/[A-Za-z0-9_.-]+\.md)`")
MARKDOWN_LINK_RE = re.compile(r"\]\((?!https?://|mailto:|#)([^)]+)\)")


def _strip_link_target(target: str) -> str:
    target = target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")]
    return target.split("#", 1)[0]


def main() -> int:
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    for relative in REQUIRED:
        check((ROOT / relative).is_file(), f"missing required file: {relative}")

    skill_path = ROOT / "SKILL.md"
    skill_text = skill_path.read_text(encoding="utf-8") if skill_path.is_file() else ""
    frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", skill_text, re.DOTALL)
    check(frontmatter is not None, "SKILL.md must start with a YAML frontmatter block")

    fields: dict[str, str] = {}
    if frontmatter:
        for line in frontmatter.group(1).splitlines():
            if line and not line.startswith((" ", "\t")) and ":" in line:
                key, value = line.split(":", 1)
                fields[key.strip()] = value.strip()

    name = fields.get("name", "")
    description = fields.get("description", "")
    check(name == EXPECTED_NAME, f"frontmatter name should be {EXPECTED_NAME!r}, got {name!r}")
    check(
        re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) is not None and len(name) <= 64,
        "frontmatter name must be 1-64 lowercase letters/digits/hyphens",
    )
    check(2 <= len(description) <= 1024, "frontmatter description must be 2-1024 characters")
    check(fields.get("license") == "MIT", "frontmatter must declare license: MIT")
    check(bool(fields.get("compatibility")), "frontmatter must include a compatibility note")

    license_path = ROOT / "LICENSE"
    if license_path.is_file():
        license_text = license_path.read_text(encoding="utf-8")
        check(license_text.startswith("MIT License"), "LICENSE must contain the MIT License text")

    evidence_path = ROOT / "references" / "evidence.md"
    evidence_text = evidence_path.read_text(encoding="utf-8") if evidence_path.is_file() else ""
    ids = EVIDENCE_HEADING_RE.findall(evidence_text)
    check(bool(ids), "references/evidence.md contains no numbered evidence rows")
    check(len(ids) == len(set(ids)), "references/evidence.md has duplicate evidence ids")
    if ids:
        expected_ids = [f"E{i:02d}" for i in range(1, len(ids) + 1)]
        check(sorted(ids) == expected_ids, "evidence ids must be contiguous E01..E##")

    markdown_files = sorted(ROOT.rglob("*.md"))
    cited: set[str] = set()
    citation_count = 0
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT).as_posix()
        for evidence_id in EVIDENCE_CITATION_RE.findall(text):
            cited.add(evidence_id)
            citation_count += 1
            check(
                evidence_id in ids,
                f"{relative}: citation [{evidence_id}] is not defined in references/evidence.md",
            )

        for reference in REFERENCE_PATH_RE.findall(text):
            check(
                (ROOT / reference).is_file(),
                f"{relative}: missing referenced file {reference}",
            )

        for raw_target in MARKDOWN_LINK_RE.findall(text):
            target = _strip_link_target(raw_target)
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            check(
                (path.parent / target).exists(),
                f"{relative}: broken relative link {raw_target!r}",
            )

    unreferenced = sorted(set(ids) - cited)
    check(not unreferenced, f"evidence entries never cited anywhere: {', '.join(unreferenced)}")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(
        "Skill validation passed: "
        f"name={name}; description={len(description)} chars; "
        f"references={len(ids)} evidence entries; citations={citation_count}; "
        f"markdown_files={len(markdown_files)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
