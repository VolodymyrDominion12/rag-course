#!/usr/bin/env python3
"""
Автоматична перевірка уроку курсу проти стандарту глибини (AGENTS.md).

    python3 tools/check_lesson.py modules/01-foundations/01.01-llm-recap.md
    python3 tools/check_lesson.py --all-written
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STATUS_RE = re.compile(r"<!--\s*status:\s*(\w+)\s*-->")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
MERMAID_RE = re.compile(r"```mermaid\b.*?```", re.DOTALL)
DETAILS_RE = re.compile(r"<details>", re.IGNORECASE)
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+", re.MULTILINE)
SOURCE_LINE_RE = re.compile(r"^\s*\d+\.\s+.+", re.MULTILINE)


def check_file(path: Path) -> tuple[bool, dict, list[str]]:
    text = path.read_text(encoding="utf-8")
    words = len(re.findall(r"\S+", text))
    st_m = STATUS_RE.search(text)
    status = st_m.group(1) if st_m else "missing"

    mermaid_blocks = MERMAID_RE.findall(text)
    tables = len(TABLE_SEP_RE.findall(text))
    answers = len(DETAILS_RE.findall(text))

    # Count numbered sources under ## Джерела
    sources = 0
    src_split = re.split(r"^##\s+Джерела\b.*$", text, maxsplit=1, flags=re.MULTILINE)
    if len(src_split) == 2:
        src_body = re.split(r"^##\s+", src_split[1], maxsplit=1, flags=re.MULTILINE)[0]
        sources = len(SOURCE_LINE_RE.findall(src_body))

    # Check relative links
    broken_links = []
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            broken_links.append(target)

    # Minimum thresholds (module 00 has lower word minimum)
    is_intro = "00-intro" in str(path)
    min_words = 3500 if is_intro else 6000

    issues = []
    if words < min_words:
        issues.append(f"words={words} < {min_words}")
    if len(mermaid_blocks) < 2:
        issues.append(f"mermaid={len(mermaid_blocks)} < 2")
    if tables < 2:
        issues.append(f"tables={tables} < 2")
    if answers < 8:
        issues.append(f"details_answers={answers} < 8")
    if sources < 6:
        issues.append(f"sources={sources} < 6")
    if "Актуально на:** 2026-12" not in text and "Актуально на: 2026-12" not in text:
        issues.append("missing 'Актуально на: 2026-12'")
    if broken_links:
        issues.append(f"broken_links={broken_links}")

    metrics = {
        "status": status,
        "words": words,
        "mermaid": len(mermaid_blocks),
        "tables": tables,
        "answers": answers,
        "sources": sources,
        "broken_links": len(broken_links),
    }
    return len(issues) == 0, metrics, issues


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print("Usage: check_lesson.py <file.md> [...] | --all-written")
        sys.exit(2)

    if args == ["--all-written"]:
        files = sorted(
            p for p in (ROOT / "modules").glob("*/*.md")
            if p.name != "README.md"
            and STATUS_RE.search(p.read_text(encoding="utf-8"))
            and STATUS_RE.search(p.read_text(encoding="utf-8")).group(1) != "planned"
        )
    else:
        files = [Path(a) if Path(a).is_absolute() else ROOT / a for a in args]

    all_ok = True
    for f in files:
        ok, m, issues = check_file(f)
        rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        icon = "PASS" if ok else "FAIL"
        print(
            f"[{icon}] {rel} | status={m['status']} words={m['words']} "
            f"mermaid={m['mermaid']} tables={m['tables']} answers={m['answers']} "
            f"sources={m['sources']}"
        )
        for iss in issues:
            print(f"       - {iss}")
        if not ok:
            all_ok = False
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
