#!/usr/bin/env python3
"""Optional file checks; narrative quality and reading depth require manual review."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

MODES = ("overview", "full", "quick", "critique", "equations", "partial")
IMAGE_RE = re.compile(r"!\[\[([^\]]+)\]\]|!\[[^\]]*\]\(([^\n]+?)\)")


def validate_paper(text: str, *, mode: str = "full", evaluation: bool = True) -> list[str]:
    """Legacy parameters remain accepted; neither headings nor evaluation are prescribed."""
    errors = []
    if not re.search(r"(?m)^#\s+\S", text):
        errors.append("Missing note title / 缺少笔记标题。")
    front = re.match(r"\A\ufeff?---\s*\n(.*?)\n---(?:\s*\n|$)", text, re.S)
    if front is None:
        errors.append("Missing YAML metadata / 缺少 YAML 元数据。")
    else:
        for field in ("source", "created", "language", "reading_mode", "reading_scope"):
            value = re.search(rf"(?m)^{field}:[ \t]*([^\n]*)", front.group(1))
            if value is None or not value.group(1).strip().strip("\"'"):
                errors.append(f"Missing metadata / 缺少元数据: {field}")
        declared = re.search(r"(?m)^reading_mode:[ \t]*([^\n]+)", front.group(1))
        if declared and declared.group(1).strip().strip("\"'") not in MODES:
            errors.append("Unknown reading_mode / 未识别的阅读模式。")
    prose = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*", "", text)
    if prose.count("$$") % 2:
        errors.append("Unpaired display-math delimiters / 块公式定界符未配对。")
    return errors


def validate_concept(text: str) -> list[str]:
    return [] if re.search(r"(?m)^#\s+\S", text) else ["Missing concept title / 缺少概念标题。"]


def local_image_errors(text: str, path: Path) -> list[str]:
    errors = []
    for match in IMAGE_RE.finditer(text):
        target = match.group(1) or match.group(2)
        if match.group(1):
            target = target.split("|", 1)[0]
        elif target.startswith("<") and ">" in target:
            target = target[1:target.index(">")]
        else:
            target = re.split(r'\s+["\x27]', target, maxsplit=1)[0]
        if re.match(r"^(?:https?://|data:)", target, re.I):
            continue
        target = unquote(target.split("#", 1)[0])
        image = Path(target)
        candidates = [image] if image.is_absolute() else [root / image for root in path.resolve().parents]
        if not any(candidate.is_file() for candidate in candidates):
            errors.append(f"Missing local image / 本地图片不存在: {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--concept", action="store_true")
    parser.add_argument("--mode", choices=MODES, default=None)
    parser.add_argument("--no-evaluation", action="store_true", help="Accepted for backward compatibility.")
    args = parser.parse_args()
    try:
        text = args.path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate_concept(text) if args.concept else validate_paper(text, mode=args.mode or "full")
    errors.extend(local_image_errors(text, args.path))
    for error in errors:
        print("FAIL: " + error)
    if not errors:
        print(f"OK: {args.path}; basic file checks only. Review accuracy, depth and narrative manually.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
