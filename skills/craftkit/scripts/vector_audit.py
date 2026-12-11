#!/usr/bin/env python3
"""Audit vector canvas document JSON exports for layout, geometry, and copy defects."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

BANNED_COPY_RE = re.compile(r"\b(lorem|ipsum|placeholder|todo|tbd|sample)\b", re.I)
RAW_TONE_RE = re.compile(r"\b(BLUE|PURPLE|NEUTRAL|DANGER|SUCCESS|WARNING)\b")
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)
DIVIDER_TOKENS = ("Sep", "Div", "Divider", "Rule", "Line", "Handle", "Track", "AccentDot", "Border")
TEMPLATE_TOKENS = ("Shell_Base", "Template_Scratch")
CONTAINER_TYPES = {"frame", "group", "component", "instance"}


def parse_expected_frames(raw: str | None) -> list[int] | None:
    """Parse comma-separated expected frame counts per page."""
    if raw is None:
        return None
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if not parts:
        raise ValueError("--expected-frames requires at least one non-negative integer")
    counts = [int(p) for p in parts]
    if any(c < 0 for c in counts):
        raise ValueError("--expected-frames values must be non-negative")
    return counts


def load_document_data(path_str: str) -> dict[str, Any]:
    """Load and validate the basic structure of a vector canvas document JSON export."""
    path = Path(path_str)
    if not path.is_file():
        raise FileNotFoundError(f"Document tree JSON file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("pages"), list):
        raise ValueError("Document tree JSON must be an object containing a 'pages' array")
    return data


def _num(node: dict[str, Any], key: str) -> float:
    val = node.get(key)
    return float(val) if isinstance(val, (int, float)) else 0.0


def _detect_copy_reasons(chars: str) -> list[str]:
    reasons: list[str] = []
    if "\\n" in chars or "\\t" in chars:
        reasons.append("literal-escape")
    if "\u2014" in chars:
        reasons.append("em-dash")
    if "\u2013" in chars:
        reasons.append("en-dash")
    if "\u2713" in chars:
        reasons.append("checkmark-u2713")
    if EMOJI_RE.search(chars):
        reasons.append("emoji")
    raw_tones = RAW_TONE_RE.findall(chars)
    if raw_tones:
        reasons.append(f"raw-tone:{raw_tones}")
    banned = BANNED_COPY_RE.findall(chars)
    if banned:
        reasons.append(f"banned:{banned}")
    return reasons


def audit_document(
    data: dict[str, Any],
    expected_frames: list[int] | None = None,
    max_overflow: float = 1.5,
    max_hclip: float = 0.5,
) -> dict[str, Any]:
    """Run geometry, copy, overlap, and structure audits on an exported vector document."""
    pages = data.get("pages", [])
    page_summaries: list[dict[str, Any]] = []
    frame_mismatches: list[dict[str, Any]] = []
    leftover_templates: list[dict[str, Any]] = []
    overlaps: list[dict[str, Any]] = []
    zero_dims: list[dict[str, Any]] = []
    copy_issues: list[dict[str, Any]] = []
    horizontal_clips: list[dict[str, Any]] = []
    overflows: list[dict[str, Any]] = []
    total_frames = 0

    for idx, page in enumerate(pages):
        pname = page.get("name", f"Page {idx + 1}")
        pid = page.get("id")
        children = page.get("children") or []
        total_frames += len(children)
        exp = expected_frames[idx] if expected_frames and idx < len(expected_frames) else None
        page_summaries.append({"id": pid, "name": pname, "frames": len(children), "expected": exp})

        if exp is not None and len(children) != exp:
            frame_mismatches.append({"page": pname, "page_id": pid, "actual": len(children), "expected": exp})

        for frame in children:
            fname = frame.get("name", "")
            if any(tok in fname for tok in TEMPLATE_TOKENS):
                leftover_templates.append({"page": pname, "id": frame.get("id"), "name": fname})

        for i in range(len(children)):
            a = children[i]
            ax, ay, aw, ah = _num(a, "x"), _num(a, "y"), _num(a, "width"), _num(a, "height")
            for j in range(i + 1, len(children)):
                b = children[j]
                bx, by, bw, bh = _num(b, "x"), _num(b, "y"), _num(b, "width"), _num(b, "height")
                if ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by:
                    overlaps.append({
                        "page": pname,
                        "a_id": a.get("id"),
                        "a_name": a.get("name", ""),
                        "b_id": b.get("id"),
                        "b_name": b.get("name", ""),
                    })

    if expected_frames is not None and len(pages) != len(expected_frames):
        frame_mismatches.append({
            "page": "<document>",
            "page_id": None,
            "actual_pages": len(pages),
            "expected_pages": len(expected_frames),
        })

    def walk(node: dict[str, Any], page_name: str, top_id: Any, top_name: str) -> None:
        nid = node.get("id")
        name = node.get("name", "")
        ntype = node.get("type", "")
        w, h = _num(node, "width"), _num(node, "height")
        chars = node.get("characters")

        is_divider = any(tok in name for tok in DIVIDER_TOKENS)
        if ntype != "vector" and not is_divider and (w <= 0.5 or h <= 0.5):
            zero_dims.append({
                "page": page_name,
                "top": top_name,
                "id": nid,
                "name": name,
                "type": ntype,
                "width": round(w, 2),
                "height": round(h, 2),
            })

        if isinstance(chars, str):
            reasons = _detect_copy_reasons(chars)
            if reasons:
                copy_issues.append({
                    "page": page_name,
                    "top": top_name,
                    "id": nid,
                    "name": name,
                    "reasons": reasons,
                    "snippet": chars[:80],
                })

        children = node.get("children") or []
        if children and ntype in CONTAINER_TYPES:
            pclip = bool(node.get("clip", False) or node.get("clipsContent", False))
            for child in children:
                cid = child.get("id")
                cname = child.get("name", "")
                ctype = child.get("type", "")
                cx, cy, cw, ch = _num(child, "x"), _num(child, "y"), _num(child, "width"), _num(child, "height")
                right_ov = (cx + cw) - w
                bot_ov = (cy + ch) - h
                max_ov = max(right_ov, bot_ov, -cx, -cy)
                tol = 4.0 if ctype == "vector" else max_overflow

                if pclip and ctype != "vector" and (right_ov > max_hclip or cw > w + max_hclip):
                    horizontal_clips.append({
                        "page": page_name,
                        "top": top_name,
                        "parent_id": nid,
                        "parent_name": name,
                        "parent_width": round(w, 1),
                        "child_id": cid,
                        "child_name": cname,
                        "cx": round(cx, 1),
                        "child_width": round(cw, 1),
                        "chars": (child.get("characters") or "")[:45],
                    })

                if max_ov > tol:
                    overflows.append({
                        "page": page_name,
                        "top_id": top_id,
                        "top": top_name,
                        "parent_id": nid,
                        "parent_name": name,
                        "pclip": pclip,
                        "pw": round(w, 1),
                        "ph": round(h, 1),
                        "child_id": cid,
                        "child_name": cname,
                        "ctype": ctype,
                        "cx": round(cx, 1),
                        "cy": round(cy, 1),
                        "cw": round(cw, 1),
                        "ch": round(ch, 1),
                        "over": round(max_ov, 1),
                        "chars": (child.get("characters") or "")[:45],
                    })

                walk(child, page_name, top_id, top_name)

    for page in pages:
        pname = page.get("name", "")
        for top in page.get("children") or []:
            walk(top, pname, top.get("id"), top.get("name", ""))

    overflows.sort(key=lambda item: -item["over"])
    issue_total = (
        len(frame_mismatches)
        + len(leftover_templates)
        + len(overlaps)
        + len(zero_dims)
        + len(copy_issues)
        + len(horizontal_clips)
        + len(overflows)
    )
    return {
        "passed": issue_total == 0,
        "total_frames": total_frames,
        "expected_total_frames": sum(expected_frames) if expected_frames is not None else None,
        "pages": page_summaries,
        "counts": {
            "frame_mismatches": len(frame_mismatches),
            "leftover_templates": len(leftover_templates),
            "overlaps": len(overlaps),
            "zero_dims": len(zero_dims),
            "copy_issues": len(copy_issues),
            "horizontal_clips": len(horizontal_clips),
            "overflows": len(overflows),
        },
        "frame_mismatches": frame_mismatches,
        "leftover_templates": leftover_templates,
        "overlaps": overlaps,
        "zero_dims": zero_dims,
        "copy_issues": copy_issues,
        "horizontal_clips": horizontal_clips,
        "overflows": overflows,
    }


def format_text_report(report: dict[str, Any]) -> str:
    """Format an audit result dict into a human-readable summary."""
    lines = ["=== 1. PAGE STRUCTURE & FRAME COUNTS ==="]
    for p in report["pages"]:
        exp_str = f" (expected {p['expected']})" if p["expected"] is not None else ""
        lines.append(f"Page {p['id']} ({p['name']}): {p['frames']} frames{exp_str}")

    exp_tot = f" (expected {report['expected_total_frames']})" if report["expected_total_frames"] is not None else ""
    counts = report["counts"]
    lines.append(f"Total top-level frames: {report['total_frames']}{exp_tot}")
    lines.append(f"Frame count mismatches: {counts['frame_mismatches']}")
    for fm in report["frame_mismatches"][:20]:
        lines.append(f"  MISMATCH: {fm}")
    lines.append(f"Leftover templates: {counts['leftover_templates']}")
    for lt in report["leftover_templates"][:20]:
        lines.append(f"  TEMPLATE: {lt}")
    lines.append(f"Top-level overlaps: {counts['overlaps']}")
    for ov in report["overlaps"][:20]:
        lines.append(f"  OVERLAP: {ov}")

    lines.append(f"\n=== 2. ZERO-WIDTH / ZERO-HEIGHT NON-DIVIDER NODES: {counts['zero_dims']} ===")
    for z in report["zero_dims"][:50]:
        lines.append(f"  ZERO: {z}")

    lines.append(f"\n=== 3. COPY DEFECTS (escapes, em/en dash, u2713, emoji, raw tone, banned): {counts['copy_issues']} ===")
    for ci in report["copy_issues"][:80]:
        lines.append(f"  COPY: {ci}")

    lines.append(f"\n=== 4. HORIZONTAL CLIPS (>0.5px inside clip container): {counts['horizontal_clips']} ===")
    for hc in report["horizontal_clips"][:80]:
        lines.append(f"  HCLIP: {hc}")

    lines.append(f"\n=== 5. OVERFLOW / CLIPPING ISSUES: {counts['overflows']} ===")
    for ov in report["overflows"][:120]:
        ch_str = f" {ov['chars']!r}" if ov["chars"] else ""
        lines.append(
            f"  [{ov['page']}] {ov['top']} ({ov['top_id']}) | "
            f"parent {ov['parent_id']}:{ov['parent_name']} ({ov['pw']}x{ov['ph']}, clip={ov['pclip']}) <- "
            f"child {ov['child_id']}:{ov['child_name']} [{ov['ctype']}] at ({ov['cx']},{ov['cy']}) "
            f"{ov['cw']}x{ov['ch']} over={ov['over']}{ch_str}"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit vector canvas document JSON exports for layout, geometry, and copy defects."
    )
    parser.add_argument("input_json", help="Path to document tree JSON output file")
    parser.add_argument(
        "--expected-frames",
        help="Comma-separated expected top-level frame counts per page (e.g. 1,4,12,13,13,3)",
    )
    parser.add_argument(
        "--max-overflow",
        type=float,
        default=1.5,
        help="Maximum non-vector child overflow tolerance in px (default: 1.5)",
    )
    parser.add_argument(
        "--max-hclip",
        type=float,
        default=0.5,
        help="Maximum horizontal clip tolerance inside clip containers in px (default: 0.5)",
    )
    parser.add_argument("--json", action="store_true", help="Output audit results as JSON")
    args = parser.parse_args(argv)

    if args.max_overflow < 0 or args.max_hclip < 0:
        parser.error("--max-overflow and --max-hclip must be non-negative")

    try:
        expected = parse_expected_frames(args.expected_frames)
        data = load_document_data(args.input_json)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    report = audit_document(
        data,
        expected_frames=expected,
        max_overflow=args.max_overflow,
        max_hclip=args.max_hclip,
    )

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_text_report(report))

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
