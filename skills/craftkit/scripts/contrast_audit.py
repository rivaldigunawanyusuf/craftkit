#!/usr/bin/env python3
"""Verify WCAG 2.x color contrast ratios for hex foreground/background pairs."""

from __future__ import annotations

import argparse
import json
import re
import sys

LEVEL_THRESHOLDS = {
    "aa": 4.5,
    "aa-large": 3.0,
    "ui": 3.0,
    "aaa": 7.0,
    "aaa-large": 4.5,
}

HEX_RE = re.compile(r"^#?(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex_color(value: str) -> tuple[str, tuple[int, int, int]]:
    """Normalize a 3- or 6-digit hex color string into canonical #rrggbb and RGB tuple."""
    raw = value.strip()
    if not HEX_RE.match(raw):
        raise ValueError(f"Invalid hex color: {value!r}")
    digits = raw.lstrip("#").lower()
    if len(digits) == 3:
        digits = "".join(ch * 2 for ch in digits)
    r = int(digits[0:2], 16)
    g = int(digits[2:4], 16)
    b = int(digits[4:6], 16)
    return f"#{digits}", (r, g, b)


def linearize_channel(channel_8bit: int) -> float:
    """Convert an 8-bit sRGB channel to linear luminance per WCAG 2.x."""
    srgb = channel_8bit / 255.0
    if srgb <= 0.04045:
        return srgb / 12.92
    return ((srgb + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    """Compute relative luminance L in [0.0, 1.0]."""
    r, g, b = (linearize_channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_rgb: tuple[int, int, int], bg_rgb: tuple[int, int, int]) -> float:
    """Compute WCAG contrast ratio between two RGB colors."""
    l1 = relative_luminance(fg_rgb)
    l2 = relative_luminance(bg_rgb)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def evaluate_pair(fg_raw: str, bg_raw: str, threshold: float) -> dict[str, object]:
    """Evaluate a single foreground/background pair against a target threshold."""
    fg_hex, fg_rgb = parse_hex_color(fg_raw)
    bg_hex, bg_rgb = parse_hex_color(bg_raw)
    ratio = contrast_ratio(fg_rgb, bg_rgb)
    return {
        "foreground": fg_hex,
        "background": bg_hex,
        "ratio": round(ratio, 2),
        "threshold": threshold,
        "pass": ratio >= threshold,
        "wcag": {
            "aa_normal": ratio >= 4.5,
            "aa_large_or_ui": ratio >= 3.0,
            "aaa_normal": ratio >= 7.0,
            "aaa_large": ratio >= 4.5,
        },
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check WCAG 2.x contrast ratios for foreground and background hex pairs."
    )
    parser.add_argument("fg", nargs="?", help="Foreground hex color (for example #18181b)")
    parser.add_argument("bg", nargs="?", help="Background hex color (for example #fafafa)")
    parser.add_argument(
        "--pair",
        action="append",
        default=[],
        metavar="FG:BG",
        help="Color pair in FG:BG format; may be passed multiple times",
    )
    parser.add_argument(
        "--level",
        choices=sorted(LEVEL_THRESHOLDS),
        default="aa",
        help="Required conformance level (default: aa, 4.5:1)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    raw_pairs: list[tuple[str, str]] = []
    if args.fg or args.bg:
        if not (args.fg and args.bg):
            parser.error("Provide both foreground and background hex colors.")
        raw_pairs.append((args.fg, args.bg))

    for item in args.pair:
        if ":" not in item:
            print(f"Error: --pair must use FG:BG syntax, got {item!r}", file=sys.stderr)
            return 2
        fg_part, bg_part = item.split(":", 1)
        raw_pairs.append((fg_part, bg_part))

    if not raw_pairs:
        parser.print_help(sys.stderr)
        return 2

    threshold = LEVEL_THRESHOLDS[args.level]
    results = []
    try:
        for fg_raw, bg_raw in raw_pairs:
            results.append(evaluate_pair(fg_raw, bg_raw, threshold))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    all_passed = all(bool(item["pass"]) for item in results)

    if args.json:
        print(
            json.dumps(
                {"level": args.level, "threshold": threshold, "passed": all_passed, "results": results},
                indent=2,
            )
        )
    else:
        for item in results:
            status = "PASS" if item["pass"] else "FAIL"
            print(
                f"{status} {item['foreground']} on {item['background']} -> "
                f"{item['ratio']:.2f}:1 (required >= {threshold:.1f}:1 [{args.level}])"
            )

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
