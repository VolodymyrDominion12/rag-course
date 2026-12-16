#!/usr/bin/env python3
"""
Рекурсивний конвертер Markdown → простий текст.

Для кожного знайденого *.md створює однойменний *.txt (та сама назва,
розширення .txt) із простим текстовим форматуванням: без Markdown-розмітки,
але зі збереженням заголовків, списків, таблиць, коду та формул.

Приклади:

    python3 tools/md_to_txt.py
    python3 tools/md_to_txt.py modules research
    python3 tools/md_to_txt.py --out text
    python3 tools/md_to_txt.py --dry-run
    python3 tools/md_to_txt.py --skip-existing --verbose

За замовчуванням *.txt пишеться поруч із відповідним *.md. Опція --out DIR
створює дзеркальну структуру папок у DIR. Службові теки (приховані, .git,
node_modules, __pycache__ тощо) за замовчуванням пропускаються.

Для роботи потрібен pandoc (перевірка: `pandoc --version`).
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Теки, які не має сенсу конвертувати: це не зміст курсу.
SKIPPED_DIRS = {
    "node_modules",
    "__pycache__",
    ".git",
    ".idea",
    ".venv",
    "venv",
    "env",
    "site-packages",
    "dist",
    "build",
}

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
CLOSE_FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*$")
DETAILS_OPEN_RE = re.compile(r"<details\b[^>]*>", re.IGNORECASE)
DETAILS_CLOSE_RE = re.compile(r"</details\s*>", re.IGNORECASE)
SUMMARY_RE = re.compile(r"<summary\b[^>]*>(.*?)</summary>", re.IGNORECASE | re.DOTALL)
BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


def preprocess_markdown(text: str) -> str:
    """Прибирає HTML-обгортки, які pandoc у plain-режимі губить.

    Зокрема, зберігаємо текст <summary>Відповідь</summary> (інакше pandoc
    викидає його разом із тегом) та переносимо рядки всередині цитат, щоб
    шапка уроку не злипалася в один абзац.
    """
    lines = text.splitlines()
    out: list[tuple[str, bool]] = []
    fence_char: str | None = None
    fence_len = 0

    for raw in lines:
        close = CLOSE_FENCE_RE.match(raw)
        if fence_char is not None:
            # Усередині коду нічого не чіпаємо.
            if (
                close
                and close.group(1)[0] == fence_char
                and len(close.group(1)) >= fence_len
            ):
                fence_char = None
            out.append((raw, True))
            continue

        opening = FENCE_RE.match(raw)
        if opening:
            fence_char = opening.group(1)[0]
            fence_len = len(opening.group(1))
            out.append((raw, True))
            continue

        line = DETAILS_OPEN_RE.sub("", raw)
        line = DETAILS_CLOSE_RE.sub("", line)
        line = SUMMARY_RE.sub(lambda m: m.group(1).strip(), line)
        line = BR_RE.sub("\n", line)

        for part in line.split("\n"):
            out.append((part, False))

    # У межах блоку цитати кожен рядок зазвичай є окремим полем
    # (наприклад, **Модуль:** / **Зрілість підходу:** / ...).
    # Pandoc plain інакше склеює їх в один рядок.
    for i in range(len(out) - 1):
        line, in_code = out[i]
        next_line, next_in_code = out[i + 1]
        if (
            not in_code
            and not next_in_code
            and line.lstrip().startswith(">")
            and next_line.lstrip().startswith(">")
        ):
            out[i] = (line.rstrip() + "  ", in_code)

    return "\n".join(line for line, _ in out)


def normalize_text(text: str) -> str:
    """Нормалізує переноси рядків і зайві порожні рядки."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.splitlines())
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def convert_markdown(text: str) -> str:
    """Перетворює Markdown у простий текст через pandoc."""
    processed = preprocess_markdown(text)
    result = subprocess.run(
        [
            "pandoc",
            "--from=gfm",
            "--to=plain",
            "--wrap=none",
            "--quiet",
        ],
        input=processed,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "pandoc завершився з помилкою")
    return normalize_text(result.stdout)


def iter_markdown(
    root: Path, *, include_hidden: bool = False, include_vendor: bool = False
) -> list[Path]:
    """Повертає відсортований список *.md у root з урахуванням винятків."""
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        dirnames[:] = sorted(
            name
            for name in dirnames
            if name != ".git"
            and (include_hidden or not name.startswith("."))
            and (include_vendor or name not in SKIPPED_DIRS)
        )
        for name in sorted(filenames):
            if name.lower().endswith(".md") and (
                include_hidden or not name.startswith(".")
            ):
                found.append(current / name)
    return found


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Рекурсивно конвертувати всі Markdown-файли в однойменні .txt "
            "з простим текстовим форматуванням."
        )
    )
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        help="Теки або .md-файли (за замовчуванням корінь курсу).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        metavar="DIR",
        help="Писати .txt у дзеркальну структуру DIR (за замовчуванням поруч із .md).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Нічого не записувати, лише показати, що буде зроблено.",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Не перезаписувати вже наявні .txt.",
    )
    parser.add_argument(
        "--include-hidden",
        action="store_true",
        help="Заходити в приховані теки (крім .git).",
    )
    parser.add_argument(
        "--include-vendor",
        action="store_true",
        help="Не пропускати node_modules, __pycache__, venv тощо.",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Друкувати кожен файл."
    )
    parser.add_argument(
        "-q", "--quiet", action="store_true", help="Не друкувати підсумок."
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if not shutil.which("pandoc"):
        print(
            "Помилка: не знайдено pandoc. Встановіть його, наприклад: "
            "sudo apt install pandoc",
            file=sys.stderr,
        )
        return 2

    targets = args.paths or [ROOT]
    out_root = args.out.resolve() if args.out else None
    found = converted = skipped = errors = 0

    for target in targets:
        target = target.resolve()
        if not target.exists():
            print(f"Помилка: шлях не існує: {target}", file=sys.stderr)
            errors += 1
            continue

        if target.is_file():
            sources = [target] if target.suffix.lower() == ".md" else []
            base = target
        else:
            sources = iter_markdown(
                target,
                include_hidden=args.include_hidden,
                include_vendor=args.include_vendor,
            )
            base = target

        for source in sources:
            found += 1
            if out_root is None:
                destination = source.with_suffix(".txt")
            else:
                relative = (
                    Path(source.name)
                    if base.is_file()
                    else source.relative_to(base)
                )
                destination = out_root / relative.with_suffix(".txt")

            if args.skip_existing and destination.exists():
                skipped += 1
                if args.verbose:
                    print(f"пропущено (вже є): {source}")
                continue

            if args.dry_run:
                if args.verbose:
                    print(f"[dry-run] {source} -> {destination}")
                converted += 1
                continue

            try:
                markdown = source.read_text(encoding="utf-8")
                plain = convert_markdown(markdown)
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_text(plain, encoding="utf-8")
                converted += 1
                if args.verbose:
                    print(f"{source} -> {destination}")
            except (OSError, UnicodeError, RuntimeError) as exc:
                errors += 1
                print(f"Помилка ({source}): {exc}", file=sys.stderr)

    if not args.quiet:
        mode = " [dry-run]" if args.dry_run else ""
        print(
            f"Знайдено .md: {found}; конвертовано: {converted}{mode}; "
            f"пропущено: {skipped}; помилок: {errors}"
        )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
