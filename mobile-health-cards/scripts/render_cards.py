#!/usr/bin/env python3
"""Render a standalone health-card preview from JSON on stdin."""

import argparse
import json
from pathlib import Path
import re
import sys


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "phone-cards.html"
DATA_BLOCK = re.compile(r'(<script id="card-data" type="application/json">).*?(</script>)', re.S)


def validate_step(step, allow_body_map=False):
    if not isinstance(step, dict):
        raise ValueError("每道追问须为 JSON 对象。")
    if not isinstance(step.get("question"), str) or not step["question"].strip():
        raise ValueError("question 必须为非空文本。")
    options = step.get("options")
    if not isinstance(options, list) or len(options) not in (0, 2, 3, 4) or any(
        not isinstance(option, dict) or any(
            not isinstance(option.get(field), str) or not option[field].strip()
            for field in ("label", "answer")
        ) for option in options
    ):
        raise ValueError("options 应为空数组，或包含 2–4 个带 label 和 answer 的选项。")
    if len({option["label"].strip() for option in options}) != len(options):
        raise ValueError("选项 label 不能重复。")
    multiple = step.get("multiple", False)
    if not isinstance(multiple, bool) or (multiple and not options):
        raise ValueError("multiple 必须为布尔值，多选题须包含选项。")
    if "layout" in step and (
        step["layout"] != "abdomen" or not allow_body_map or multiple or len(options) != 3
    ):
        raise ValueError("abdomen 布局仅适用于逐题流程的第一道单选题，须有三个选项。")
    for option in options:
        exclusive = option.get("exclusive", False)
        if not isinstance(exclusive, bool) or (exclusive and not multiple):
            raise ValueError("exclusive 必须为布尔值，仅可用于多选题。")


def validate(data):
    if not isinstance(data, dict):
        raise ValueError("输入必须为 JSON 对象。")
    if not isinstance(data.get("source"), str):
        raise ValueError("source 必须为字符串，可以为空。")
    summary = data.get("summary")
    if not isinstance(summary, list) or any(
        not isinstance(item, str) or not item.strip() for item in summary
    ):
        raise ValueError("summary 应为非空文本组成的数组，可以为空。")
    highlights = data.get("highlights", [data["highlight"]] if "highlight" in data else [])
    if not isinstance(highlights, list) or len(highlights) > 3 or any(
        not isinstance(keyword, str) or not keyword.strip() or not any(keyword in row for row in summary)
        for keyword in highlights
    ):
        raise ValueError("highlights 应包含 0–3 个 summary 中已有的非空短语。")
    if len(set(highlights)) != len(highlights):
        raise ValueError("高亮短语不能重复。")
    steps = data.get("steps", [data])
    if not isinstance(steps, list) or not 1 <= len(steps) <= 4:
        raise ValueError("steps 应包含 1–4 道追问。")
    for index, step in enumerate(steps):
        validate_step(step, allow_body_map=index == 0 and "steps" in data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    try:
        data = json.load(sys.stdin)
        validate(data)
        payload = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
        html, count = DATA_BLOCK.subn(
            lambda match: f"{match[1]}\n{payload}\n{match[2]}",
            TEMPLATE.read_text(encoding="utf-8"),
        )
        if count != 1:
            raise ValueError("模板须包含唯一的卡片数据块。")
        with args.output.open("x", encoding="utf-8") as output:
            output.write(html)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
