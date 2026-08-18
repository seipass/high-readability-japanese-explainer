#!/usr/bin/env python3
"""Rough Japanese readability diagnostics using only the standard library.

This script does NOT measure true comprehension. It flags density patterns that are
useful during editing: sentence length, paragraph length, heading spacing, etc.
"""

from __future__ import annotations

import re
import statistics
import sys
from pathlib import Path


def percentile(values, p):
    if not values:
        return 0
    values = sorted(values)
    idx = max(0, min(len(values) - 1, int((len(values) - 1) * p)))
    return values[idx]


def main(path: str) -> None:
    raw = Path(path).read_text(encoding="utf-8")
    lines = raw.splitlines()
    headings = [x.strip() for x in lines if re.match(r"^#{1,6}\s+", x.strip())]

    body_lines = [
        x.strip() for x in lines
        if x.strip() and not re.match(r"^#{1,6}\s+", x.strip())
    ]
    body = "\n".join(body_lines)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
    paragraphs = [p for p in paragraphs if not p.lstrip().startswith("#")]

    sentences = [
        s.strip()
        for s in re.split(r"(?<=[。！？!?])", body)
        if s.strip()
    ]
    slens = [len(s) for s in sentences]
    plens = [len(re.sub(r"\s+", "", p)) for p in paragraphs]
    psents = [
        len([s for s in re.split(r"(?<=[。！？!?])", p) if s.strip()])
        for p in paragraphs
    ]

    def show(label, value):
        print(f"{label:28} {value}")

    print("Japanese Readability Diagnostics")
    print("=" * 42)
    show("Body characters", len(re.sub(r"\s+", "", body)))
    show("Sentences", len(sentences))
    show("Paragraphs", len(paragraphs))
    show("Headings", len(headings))
    if slens:
        show("Avg sentence chars", f"{statistics.mean(slens):.1f}")
        show("Median sentence chars", f"{statistics.median(slens):.1f}")
        show("P90 sentence chars", percentile(slens, 0.90))
        show("Sentences > 60 chars", sum(x > 60 for x in slens))
        show("Sentences > 80 chars", sum(x > 80 for x in slens))
    if plens:
        show("Avg paragraph chars", f"{statistics.mean(plens):.1f}")
        show("Median paragraph chars", f"{statistics.median(plens):.1f}")
        show("Avg sentences/paragraph", f"{statistics.mean(psents):.2f}")
        show("Paragraphs > 5 sentences", sum(x > 5 for x in psents))

    print("\nEditing hints")
    print("- Character counts are heuristics, not pass/fail rules.")
    print("- Inspect sentences over 60 chars for multiple cognitive jobs.")
    print("- Inspect paragraphs over 5 sentences for mixed paragraph roles.")
    print("- A good heading should predict the question answered next.")
    print("- Manually verify known -> new information flow; this script cannot.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python readability_check.py <draft.txt|draft.md>")
        raise SystemExit(2)
    main(sys.argv[1])
