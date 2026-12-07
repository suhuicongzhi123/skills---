#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""跨文件重复片段扫描（维护期工具，不进创作注入链）。

用法（在库根目录运行）：
    python 维护/duplicate_scan.py            # 默认窗口 20 字、≥3 文件
    python 维护/duplicate_scan.py --window 24 --min-files 2 --top 30

扫描范围：库根 SKILL.md 与七个内容目录（不含 维护/）。
输出：跨文件重复的中文文本片段（标点与空白归一后），按覆盖文件数排序；
重叠片段已合并。结果为人工裁定的线索，不是自动删除指令。
"""
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"维护"}
CLEAN = re.compile(r"[^\u4e00-\u9fffA-Za-z0-9]")


def plain(text: str) -> str:
    return CLEAN.sub("", text)


def collect() -> list:
    files = []
    if (ROOT / "SKILL.md").exists():
        files.append(ROOT / "SKILL.md")
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name not in SKIP_DIRS):
        for f in sorted(d.rglob("*.md")):
            files.append(f)
    return files


def _overlap(a: str, b: str) -> bool:
    n = min(len(a), len(b))
    for s in range(1, n):
        if a[s:] == b[: n - s] or b[s:] == a[: n - s]:
            return True
    return False


def main() -> int:
    args = sys.argv[1:]
    window = 20
    min_files = 3
    top = 30
    if "--window" in args:
        window = int(args[args.index("--window") + 1])
    if "--min-files" in args:
        min_files = int(args[args.index("--min-files") + 1])
    if "--top" in args:
        top = int(args[args.index("--top") + 1])

    files = collect()
    seen = {}
    for f in files:
        text = plain(io.open(f, encoding="utf-8").read())
        grams = {text[i : i + window] for i in range(max(len(text) - window + 1, 0))}
        rel = f.relative_to(ROOT).as_posix()
        for g in grams:
            seen.setdefault(g, set()).add(rel)

    repeats = [(g, sorted(fs)) for g, fs in seen.items() if len(fs) >= min_files]
    repeats.sort(key=lambda x: (-len(x[1]), x[0]))
    kept = []
    for g, fs in repeats:
        if any(_overlap(g, k) for k, _ in kept):
            continue
        kept.append((g, fs))
        if len(kept) >= top:
            break

    print(f"== 跨文件重复片段扫描（窗口 {window} 字，≥{min_files} 文件，取前 {top}）")
    print(f"扫描文件数：{len(files)}")
    if not kept:
        print("无")
    for g, fs in kept:
        print(f"「{g}」 出现于 {len(fs)} 个文件：")
        for name in fs:
            print(f"    {name}")
    print("提示：结果为人工裁定线索；确认为违规副本的，按维护规范归并至单一来源。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
