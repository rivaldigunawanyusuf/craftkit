#!/usr/bin/env python3
"""Validate CraftKit plugin manifests, skill metadata, relative links, coverage, and hygiene rules."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_MANIFEST_KEYS = ("name", "version", "description", "license")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
LOCAL_PATH_PATTERNS = (
    re.compile(r"(?<![A-Za-z0-9_:])/(?:" + "Us" + "ers|home)/"),
    re.compile(r"[A-Za-z]:\\\\(?:Users|Windows)\\\\"),
)
PROSE_DASH_RE = re.compile(r"[\u2013\u2014]")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
IGNORED_PARTS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
MAX_AGENTS_LINES = 30
MAX_AGENTS_BYTES = 1600
MAX_SKILL_BYTES = 6600
DISALLOWED_BRAND_RE = re.compile(
    r"\b("
    + "|".join(
        [
            "fig" + "craft",
            "fig" + "ma",
            "sk" + "etch",
            "pen" + "pot",
            "fra" + "mer",
            "can" + "va",
            "photo" + "shop",
            "illustra" + "tor",
            "ado" + "be",
            "atlass" + "ian",
            "ji" + "ra",
            "not" + "ion",
            "str" + "ipe",
            "tail" + "wind",
            "light" + "house",
            "ex" + "cel",
            "elec" + "tron",
            "tau" + "ri",
            "saf" + "ari",
            "flut" + "ter",
            "react native",
        ]
    )
    + r")\b",
    re.IGNORECASE,
)


def strip_code_spans_and_fences(markdown: str) -> str:
    """Remove fenced code blocks and inline code spans before scanning links or prose."""
    lines = []
    in_fence = False
    for line in markdown.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(lines)


def check_manifests(root: Path, errors: list[str]) -> None:
    manifest_paths = [
        root / "plugin.json",
        root / ".claude-plugin" / "plugin.json",
    ]
    versions: dict[str, str] = {}
    for path in manifest_paths:
        if not path.is_file():
            errors.append(f"Missing manifest: {path.relative_to(root)}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path.relative_to(root)}: {exc}")
            continue
        for key in REQUIRED_MANIFEST_KEYS:
            val = data.get(key)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"Missing or empty '{key}' in {path.relative_to(root)}")
            elif key == "version":
                versions[str(path.relative_to(root))] = val.strip()

    if len(versions) == len(manifest_paths) and len(set(versions.values())) > 1:
        summary = ", ".join(f"{k}={v}" for k, v in versions.items())
        errors.append(f"Manifest version mismatch: {summary}")


def check_skill_frontmatter(root: Path, errors: list[str]) -> None:
    skill_path = root / "skills" / "craftkit" / "SKILL.md"
    if not skill_path.is_file():
        errors.append("Missing skills/craftkit/SKILL.md")
        return

    text = skill_path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        errors.append("skills/craftkit/SKILL.md must start with YAML frontmatter")
        return

    frontmatter = match.group(1)
    if not re.search(r"^name:\s*craftkit\s*$", frontmatter, re.MULTILINE):
        errors.append("skills/craftkit/SKILL.md frontmatter must declare 'name: craftkit'")

    desc_match = re.search(
        r"^description:\s*(?:>-|\||.+)$", frontmatter, re.MULTILINE
    )
    if not desc_match:
        errors.append("skills/craftkit/SKILL.md frontmatter must declare a non-empty 'description'")


def check_agents_router_and_coverage(root: Path, errors: list[str]) -> None:
    agents_path = root / "rules" / "AGENTS.md"
    if agents_path.is_file():
        agents_text = agents_path.read_text(encoding="utf-8")
        line_count = len(agents_text.splitlines())
        byte_count = len(agents_text.encode("utf-8"))
        if line_count > MAX_AGENTS_LINES:
            errors.append(
                f"rules/AGENTS.md exceeds {MAX_AGENTS_LINES} lines (found {line_count})"
            )
        if byte_count > MAX_AGENTS_BYTES:
            errors.append(
                f"rules/AGENTS.md exceeds {MAX_AGENTS_BYTES} bytes token budget (found {byte_count})"
            )

    skill_path = root / "skills" / "craftkit" / "SKILL.md"
    skill_text = skill_path.read_text(encoding="utf-8")
    skill_bytes = len(skill_text.encode("utf-8"))
    if skill_bytes > MAX_SKILL_BYTES:
        errors.append(
            f"skills/craftkit/SKILL.md exceeds {MAX_SKILL_BYTES} bytes token budget (found {skill_bytes})"
        )

    ref_dir = root / "skills" / "craftkit" / "references"
    refs = sorted(p.name for p in ref_dir.glob("*.md"))
    readme_text = (root / "README.md").read_text(encoding="utf-8")

    for ref_name in refs:
        if ref_name not in skill_text:
            errors.append(f"Reference module {ref_name} is not mentioned in skills/craftkit/SKILL.md")
        if ref_name not in readme_text:
            errors.append(f"Reference module {ref_name} is not listed in README.md")


def check_markdown_links_and_hygiene(root: Path, errors: list[str]) -> None:
    md_files = [
        root / "README.md",
        root / "CHANGELOG.md",
        root / "CONTRIBUTING.md",
        root / "rules" / "AGENTS.md",
        root / "skills" / "craftkit" / "SKILL.md",
        *sorted((root / "skills" / "craftkit" / "references").glob("*.md")),
    ]

    for md_path in md_files:
        if not md_path.is_file():
            errors.append(f"Missing markdown file: {md_path.relative_to(root)}")
            continue

        raw_text = md_path.read_text(encoding="utf-8")
        if PROSE_DASH_RE.search(raw_text):
            errors.append(f"Disallowed em/en dash found in {md_path.relative_to(root)}")

        cleaned = strip_code_spans_and_fences(raw_text)
        if " -- " in cleaned:
            errors.append(f"Disallowed spaced double hyphen (' -- ') found in {md_path.relative_to(root)}")
        if EMOJI_RE.search(cleaned):
            errors.append(f"Disallowed decorative emoji found in {md_path.relative_to(root)}")

        for target in LINK_RE.findall(cleaned):
            href = target.strip().split()[0]
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_part = href.split("#", 1)[0]
            if not rel_part:
                continue
            resolved = (md_path.parent / rel_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken relative link in {md_path.relative_to(root)}: {href}"
                )
            elif not resolved.is_relative_to(root.resolve()):
                errors.append(
                    f"Link escapes repository root in {md_path.relative_to(root)}: {href}"
                )


def check_local_paths(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_PARTS for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in LOCAL_PATH_PATTERNS:
            if pat.search(content):
                errors.append(f"Local machine path detected in {path.relative_to(root)}")
                break


def check_brand_neutrality(root: Path, errors: list[str]) -> None:
    targets = [
        root / "README.md",
        root / "CHANGELOG.md",
        root / "rules" / "AGENTS.md",
        root / "skills" / "craftkit" / "SKILL.md",
        root / "plugin.json",
        root / ".claude-plugin" / "plugin.json",
        *sorted((root / "skills" / "craftkit" / "references").glob("*.md")),
        *[
            p
            for p in sorted((root / "skills" / "craftkit" / "scripts").glob("*.py"))
            if p.name != "skill_lint.py"
        ],
    ]
    for path in targets:
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        # Ignore repo/homepage URL lines in manifests when checking prose brand neutrality.
        if path.suffix == ".json":
            filtered_lines = [
                line for line in content.splitlines() if "https://" not in line and "http://" not in line
            ]
            content = "\n".join(filtered_lines)
        matches = sorted({m.group(0).lower() for m in DISALLOWED_BRAND_RE.finditer(content)})
        if matches:
            joined = ", ".join(matches)
            errors.append(
                f"Third-party product/brand mention(s) in {path.relative_to(root)}: {joined}"
            )


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[3]
    parser = argparse.ArgumentParser(description="Validate CraftKit repository integrity.")
    parser.add_argument("--root", type=Path, default=default_root, help="Repository root path")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    errors: list[str] = []

    check_manifests(root, errors)
    check_skill_frontmatter(root, errors)
    check_agents_router_and_coverage(root, errors)
    check_markdown_links_and_hygiene(root, errors)
    check_local_paths(root, errors)
    check_brand_neutrality(root, errors)

    if errors:
        print("CraftKit lint FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"CraftKit lint PASSED ({root.name}): manifests, SKILL.md, links, coverage, paths, brand neutrality, and typography checks clean.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
