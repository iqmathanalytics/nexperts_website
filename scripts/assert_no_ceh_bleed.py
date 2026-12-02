# -*- coding: utf-8 -*-
"""Fail the build if non-CEH course pages still contain CEH body/form bleed.

The legacy page generator historically cloned ceh.html and only patched chrome
(title/H1). Cloudflare `npm run build` must never ship those hybrids again.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CEH_MARKERS = (
    "What Is Certified Ethical Hacker",
    'name="course" value="Certified Ethical Hacker V13"',
    'name="course" value="Certified Ethical Hacker',
    # Hero chrome left behind when badge/meta substitutions miss
    "v13 AI — 2026",
    "Master 20 attack domains used by real threat actors",
    "DoD 8140 approved",
)

# Real CEH surfaces (and aliases) are allowed to contain these markers.
ALLOWLIST_NAMES = {
    "ceh.html",
    "ceh-v13-ai.html",
}


def is_allowed(path: Path) -> bool:
    name = path.name.lower()
    if name in ALLOWLIST_NAMES:
        return True
    # Defensive: any path that is clearly the CEH canonical page.
    if path.stem.lower() in {"ceh", "ceh-v13-ai"}:
        return True
    return False


def iter_course_html() -> list[Path]:
    out: list[Path] = []
    courses = ROOT / "courses"
    if courses.is_dir():
        out.extend(sorted(courses.glob("*.html")))
    for root_name in ("ceh.html", "ccna.html", "python-bootcamp.html", "data-science-with-python.html"):
        p = ROOT / root_name
        if p.is_file():
            out.append(p)
    return out


def main() -> int:
    bad: list[str] = []
    for path in iter_course_html():
        if is_allowed(path):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        hits = [m for m in CEH_MARKERS if m in text]
        if not hits:
            # Extra signal: CEH overview heading variants
            if re.search(r"What Is Certified Ethical Hacker", text, re.I):
                hits = ["What Is Certified Ethical Hacker"]
        if hits:
            rel = path.relative_to(ROOT).as_posix()
            bad.append(f"{rel}: {', '.join(hits)}")

    if bad:
        print("ERROR: CEH content bleed detected on non-CEH course pages:", file=sys.stderr)
        for line in bad:
            print(f"  - {line}", file=sys.stderr)
        print(
            "\nRefusing to deploy. Do not regenerate these pages from the CEH template "
            "(`_build_course_pages.py` / `build_legacy_seo_pages.py --force-courses`). "
            "Restore the hand-maintained HTML from git instead.",
            file=sys.stderr,
        )
        return 1

    print("OK: no CEH bleed on non-CEH course pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
