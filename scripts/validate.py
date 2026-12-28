#!/usr/bin/env python3
"""Validate the decision-roundtable skill structure.

Checks frontmatter, required sections, reference files, and that the
skill keeps its defining mechanisms (blind verdicts, evidence levels,
dissent preservation, decision card). Exit 0 = pass.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "decision-roundtable" / "SKILL.md"
REFERENCES = [
    "seat-catalog.md",
    "evidence-and-gates.md",
    "templates.md",
    "model-routing.md",
]
REQUIRED_PHRASES = [
    "盲评",
    "改判条件",
    "E0",
    "E3",
    "事实之争",
    "价值之争",
    "预测之争",
    "保留异议",
    "决策卡",
    "止损",
    "验收门禁",
    "拍板",
    "意图分析",
    "难度",
    "3–6",
    "定制四步",
    "多模型路由",
    "模型名册",
    "何时使用圆桌",
    "身份量身定制",
    "信息边界",
    "报告文档",
    "每席意见",
]
FORBIDDEN_PHRASES = [
    # The skill must not drift into celebrity cosplay.
    "扮演真实人物",
    "模仿真实人物口吻并",
]


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skill = root / "skills" / "decision-roundtable" / "SKILL.md"
    if not skill.exists():
        return [f"missing {skill}"]
    text = skill.read_text(encoding="utf-8")

    if not text.startswith("---"):
        errors.append("SKILL.md must start with YAML frontmatter")
    else:
        front = text.split("---", 2)[1]
        for key in ("name:", "description:"):
            if key not in front:
                errors.append(f"frontmatter missing {key}")
        if "name: decision-roundtable" not in front:
            errors.append("frontmatter name must be decision-roundtable")

    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            errors.append(f"SKILL.md missing required mechanism: {phrase}")
    for phrase in FORBIDDEN_PHRASES:
        if phrase in text:
            errors.append(f"SKILL.md contains forbidden drift: {phrase}")

    ref_dir = skill.parent / "references"
    for name in REFERENCES:
        if not (ref_dir / name).exists():
            errors.append(f"missing reference: {name}")

    for rel in ("README.md", "LICENSE", "examples/product-decision.md",
                "docs/design-notes.md"):
        if not (root / rel).exists():
            errors.append(f"missing {rel}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print("OK: decision-roundtable structure valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
