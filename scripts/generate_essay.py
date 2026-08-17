#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把各卷散文汇编为一篇长文，并统计汉字字数。"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from foods import FOODS  # noqa: E402
from hours import HOURS  # noqa: E402
from landscapes import LANDS  # noqa: E402
from life import LIFE  # noqa: E402
from objects import OBJECTS  # noqa: E402
from places import PLACES  # noqa: E402
from preface import EPILOGUE, PREFACE, TITLE  # noqa: E402
from solar_late import SOLAR_LATE  # noqa: E402
from solar_rest import SOLAR_REST  # noqa: E402
from solar_terms import SOLAR_TERMS  # noqa: E402

HAN_RE = re.compile(r"[\u4e00-\u9fff]")
ASCII_WORD_RE = re.compile(r"[A-Za-z]{2,}")


def han_count(text: str) -> int:
    return len(HAN_RE.findall(text))


def clean(text: str) -> str:
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines).strip()


def volume(heading: str, items: list[tuple[str, str]]) -> str:
    parts = [heading]
    for name, body in items:
        parts.append(f"{name}\n\n{clean(body)}")
    return "\n\n\n".join(parts)


def latin_in_essays(items: list[tuple[str, str]]) -> list[str]:
    hits = []
    for name, body in items:
        for word in ASCII_WORD_RE.findall(body):
            hits.append(f"{name}:{word}")
    return hits


def build() -> str:
    solar = list(SOLAR_TERMS) + list(SOLAR_REST) + list(SOLAR_LATE)
    chunks = [
        TITLE,
        "序\n\n" + clean(PREFACE),
        volume("卷一  二十四节气", solar),
        volume("卷二  十二时辰", list(HOURS)),
        volume("卷三  山河", list(LANDS)),
        volume("卷四  四方", list(PLACES)),
        volume("卷五  食物", list(FOODS)),
        volume("卷六  器物", list(OBJECTS)),
        volume("卷七  人生", list(LIFE)),
        "跋\n\n" + clean(EPILOGUE),
    ]
    return "\n\n\n".join(chunks) + "\n"


def main() -> int:
    all_items = (
        [("序", PREFACE), ("跋", EPILOGUE)]
        + list(SOLAR_TERMS)
        + list(SOLAR_REST)
        + list(SOLAR_LATE)
        + list(HOURS)
        + list(LANDS)
        + list(PLACES)
        + list(FOODS)
        + list(OBJECTS)
        + list(LIFE)
    )
    latin = latin_in_essays(all_items)
    if latin:
        print("拉丁字母：", ", ".join(latin[:40]), file=sys.stderr)
        return 1

    expected_solar = [
        "立春", "雨水", "惊蛰", "春分", "清明", "谷雨",
        "立夏", "小满", "芒种", "夏至", "小暑", "大暑",
        "立秋", "处暑", "白露", "秋分", "寒露", "霜降",
        "立冬", "小雪", "大雪", "冬至", "小寒", "大寒",
    ]
    solar_names = [n for n, _ in list(SOLAR_TERMS) + list(SOLAR_REST) + list(SOLAR_LATE)]
    if solar_names != expected_solar:
        print("节气顺序不符：", solar_names, file=sys.stderr)
        return 1

    text = build()
    out = ROOT.parent / "漫长的人间.txt"
    out.write_text(text, encoding="utf-8")
    n_han = han_count(text)
    n_all = len(text)
    print(f"写出 {out}")
    print(f"汉字 {n_han} 字，全文 {n_all} 字符")
    if n_han < 100000:
        print("汉字不足十万。", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
