#!/usr/bin/env python3
"""Validate explanation depth for paper and mechanism-concept notes."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^\)]+\)|!\[\[[^\]]+\]\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def section(text: str, heading: str, level: int = 2) -> str | None:
    marker = re.compile(rf"^{'#' * level}\s+{re.escape(heading)}\s*$", re.MULTILINE)
    match = marker.search(text)
    if not match:
        return None
    following = re.compile(rf"^#{{1,{level}}}\s+", re.MULTILINE).search(text, match.end())
    end = following.start() if following else len(text)
    return text[match.end() : end]


def clean_length(text: str) -> int:
    without_images = IMAGE_RE.sub("", text)
    without_markup = re.sub(r"[`#*_>|\-]", "", without_images)
    return len(re.sub(r"\s+", "", without_markup))


def _validate_paper_depth(text: str) -> list[str]:
    errors: list[str] = []
    method = section(text, "核心创新详解")
    if method is None:
        return ["缺少 `## 核心创新详解`；完整笔记应按创新点就地结合机制、公式和图表。"]

    if clean_length(method) < 1200:
        errors.append("核心创新详解的有效说明少于 1200 字符，可能只有摘要或图片。")

    # Contribution boundaries, not modality chapters, define the explanation unit.
    contribution_heads = list(re.finditer(r"^###\s+(.+?)\s*$", method, re.MULTILINE))
    if not contribution_heads:
        errors.append("核心创新详解中没有三级创新点标题。")
    for index, head in enumerate(contribution_heads):
        end = contribution_heads[index + 1].start() if index + 1 < len(contribution_heads) else len(method)
        body = method[head.end():end]
        for label in ("核心主张", "机制", "证据", "边界"):
            if label not in body:
                errors.append(f"创新点 `{head.group(1)}` 缺少{label}说明。")
        if clean_length(body) < 450:
            errors.append(f"创新点 `{head.group(1)}` 的有效说明少于 450 字符。")
        if "$$" not in body and not re.search(r"(?:公式|数学).{0,30}(?:不适用|未给出)|(?:不适用|未给出).{0,30}(?:公式|数学)", body):
            errors.append(f"创新点 `{head.group(1)}` 未就地展开公式，也未说明不适用原因。")

    for title in ("关键公式", "实验证据与图表解读"):
        if section(text, title) is not None:
            errors.append(f"仍有独立的 `{title}` 章节；将解释移回对应创新点。")

    # Keep the original six-part depth contract for identified functional modules.
    module_heads = list(re.finditer(r"^####\s+(.+?)\s*$", method, re.MULTILINE))
    required = ["证据锚点", "要解决的子问题", "输入与时间语义", "机制", "输出与连接", "训练与推理", "假设与失效边界"]
    for head in module_heads:
        following = re.search(r"^#{1,4}\s+", method[head.end():], re.MULTILINE)
        end = head.end() + following.start() if following else len(method)
        body = method[head.end():end]
        if "**要解决的子问题**" not in body and "**输入与时间语义**" not in body:
            continue  # Equation/figure subheadings are not functional modules.
        missing = [label for label in required if label not in body]
        if missing:
            errors.append(f"模块 `{head.group(1)}` 缺少：{', '.join(missing)}。")
        if clean_length(body) < 450:
            errors.append(f"模块 `{head.group(1)}` 的机制说明少于 450 字符。")

    if section(text, "训练与推理闭环") is None:
        errors.append("缺少 `## 训练与推理闭环`，需串联各创新的训练与部署。")

    # Figures are selected for explanatory value, without per-image field or count quotas.
    # Whether a selected visual actually supports the claim requires source review.

    anchors = re.findall(
        r"\b(?:Sec\.|Section|Fig\.|Figure|Eq\.|Equation|Algorithm|Table)\s*[A-Z]?\d+",
        text,
        re.IGNORECASE,
    )
    if len(anchors) < 3:
        errors.append("全文少于 3 个 Section/Figure/Equation/Algorithm/Table 证据锚点。")

    return errors


def _validate_concept_depth(text: str) -> list[str]:
    errors: list[str] = []
    required_sections = [
        "定义",
        "输入与输出",
        "工作机制",
        "数学形式与训练信号",
        "变体与区别",
        "假设与失效边界",
        "代表工作",
    ]
    for name in required_sections:
        body = section(text, name)
        if body is None:
            errors.append(f"机制型概念缺少 `## {name}`。")
        elif clean_length(body) < 60 and name not in {"定义", "变体与区别"}:
            errors.append(f"机制型概念的 `{name}` 内容过少。")
    return errors


# English field names map to the established local contract, not a second rubric.
ALIASES = {
    "Core contributions": "核心创新详解", "Core claim": "核心主张",
    "Boundary and judgment": "边界与判断", "Training and inference loop": "训练与推理闭环",
    "Key equations": "关键公式", "Experimental evidence and figure interpretation": "实验证据与图表解读",
    "Method details": "方法详解", "Core module breakdown": "核心模块逐一拆解",
    "Coverage inventory": "图表覆盖清单", "Evidence anchors": "证据锚点",
    "Subproblem": "要解决的子问题", "Inputs and temporal semantics": "输入与时间语义",
    "Mechanism": "机制", "Outputs and connections": "输出与连接",
    "Training and inference": "训练与推理", "Assumptions and failure boundaries": "假设与失效边界",
    "Reading purpose": "阅读目的", "Visual elements": "图中元素",
    "Key observations": "关键观察", "Evidential role": "论证作用", "Limitations and cautions": "局限与注意",
    "Definition": "定义", "Inputs and outputs": "输入与输出",
    "Mathematical form and training signals": "数学形式与训练信号",
    "Variants and distinctions": "变体与区别", "Representative work": "代表工作",
}

def normalize(text: str, concept: bool = False) -> str:
    for english, chinese in sorted(ALIASES.items(), key=lambda item: -len(item[0])):
        pattern = r"(?m)^(#{2,6}\s+)" + re.escape(english) + r"\s*$"
        heading = "工作机制" if concept and english == "Mechanism" else chinese
        text = re.sub(pattern, lambda m, h=heading: m.group(1) + h, text)
        text = text.replace("**" + english + "**", "**" + chinese + "**")
    if not concept:
        text = re.sub(r"(?i)math[^\n]{0,30}(?:not applicable|not provided)|(?:not applicable|not provided)[^\n]{0,30}math", "公式不适用", text)
        text = re.sub(r"(?i)shared figure", "共享图", text)
        text = re.sub(r"(?i)not separately (?:tested|validated)", "未单独验证", text)
        text = re.sub(r"(?i)figures? (?:are )?not provided", "未提供图表", text)
    return text

def _is_english(text: str) -> bool:
    return bool(re.search(r"(?m)^language:\s*en\s*$", text)) or "## Method details" in text or "## Core contributions" in text

def _verdict_errors(text: str) -> list[str]:
    headings = list(re.finditer(r"(?m)^##\s+(.+?)\s*$", text))
    if not headings or headings[0].group(1) not in {"研究判断", "锐评", "Research verdict", "Critical verdict"}:
        return ["研究判断必须是标题后的第一节 / Research verdict must be the first section."]
    body = text[headings[0].end():headings[1].start() if len(headings) > 1 else len(text)]
    fields = [("真正的新意", "Actual novelty"), ("最强证据", "Strongest evidence"),
              ("关键缺口", "Key gap"), ("判决", "Decision")]
    return ["研究判断缺少 / Missing verdict field: " + a for a, b in fields if a not in body and b not in body]

def validate_paper(text: str, *, mode: str = "full", evaluation: bool = True) -> list[str]:
    if mode == "full":
        errors = _validate_paper_depth(normalize(text))
        if _is_english(text):
            errors = [e for e in errors if "字符" not in e]
    else:
        errors = []
        if not re.search(r"(?m)^#\s+\S", text):
            errors.append("缺少笔记标题 / Missing title.")
        if not re.search(r"https?://|(?im:^source:)|来源", text):
            errors.append("缺少来源 / Missing source.")
        for field in ("reading_mode:", "reading_scope:", "created:"):
            if field not in text:
                errors.append("缺少元数据 / Missing metadata: " + field)
    if evaluation and mode in {"full", "critique"}:
        errors.extend(_verdict_errors(text))
    return errors

def validate_concept(text: str) -> list[str]:
    errors = _validate_concept_depth(normalize(text, concept=True))
    return [e for e in errors if "过少" not in e] if _is_english(text) else errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--concept", action="store_true")
    parser.add_argument("--mode", choices=["full", "quick", "critique", "equations", "partial"], default="full")
    parser.add_argument("--no-evaluation", action="store_true")
    args = parser.parse_args()
    try:
        text = args.path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate_concept(text) if args.concept else validate_paper(text, mode=args.mode, evaluation=not args.no_evaluation)
    if _is_english(text):
        raw = _validate_concept_depth(normalize(text, True)) if args.concept else (_validate_paper_depth(normalize(text)) if args.mode == "full" else [])
        for warning in raw:
            if "字符" in warning or "过少" in warning:
                print("WARN (manual English depth review): " + warning)
    for error in errors:
        print("FAIL: " + error)
    if not errors:
        print(f"OK: {args.path} ({'concept' if args.concept else args.mode}); source/evidence review still required")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
