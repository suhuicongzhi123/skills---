#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""体积与格式闸门（维护期工具，不进创作注入链）。

用法（在库根目录运行）：
    python 维护/size_gate.py            # 详细检查
    python 维护/size_gate.py --quiet    # 只输出结论行

检查项（阈值单一事实源 = 维护/size_gate.json）：
  [SG-1] SKILL.md 体积上限
  [SG-2] 分目录单文件体积上限
  [SG-3] 全库运行期合计体积上限（不含 维护/）
  [SG-4] 编码与换行：全库文本文件（.md/.py/.json）UTF-8 无 BOM、无 CRLF
  [SG-5] 超 100 行的运行期 .md 文件须在前 12 行内含「目录」

退出码：0 = PASS，1 = FAIL。
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = Path(__file__).resolve().parent / "size_gate.json"
TEXT_EXTS = {".md", ".py", ".json"}


def load_config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


def check():
    cfg = load_config()
    failures = []
    rows = []

    def check_encoding_and_toc(path: Path, rel: str, check_toc: bool):
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            failures.append(f"[SG-4] {rel} 带 BOM")
            return
        if b"\r\n" in raw:
            failures.append(f"[SG-4] {rel} 含 CRLF 换行")
            return
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            failures.append(f"[SG-4] {rel} 非 UTF-8: {exc}")
            return
        if check_toc:
            lines = text.splitlines()
            if len(lines) > 100 and "目录" not in "\n".join(lines[:12]):
                failures.append(f"[SG-5] {rel} 超 100 行（{len(lines)} 行）但前 12 行缺目录块")

    skill_md = ROOT / "SKILL.md"
    total = 0
    if skill_md.exists():
        size = skill_md.stat().st_size
        total += size
        rows.append(("SKILL.md", size, cfg["skill_md_max"]))
        if size > cfg["skill_md_max"]:
            failures.append(f"[SG-1] SKILL.md 超限: {size} > {cfg['skill_md_max']} 字节")
        check_encoding_and_toc(skill_md, "SKILL.md", check_toc=True)

    # 运行期七大目录体积与格式检查
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name != "维护"):
        cap = cfg["dir_caps"].get(d.name, cfg["default_file_max"])
        for f in sorted(d.rglob("*")):
            if not f.is_file() or "__pycache__" in f.parts:
                continue
            size = f.stat().st_size
            total += size
            rel = f.relative_to(ROOT).as_posix()
            if f.suffix in TEXT_EXTS:
                rows.append((rel, size, cap))
                if size > cap:
                    failures.append(f"[SG-2] {rel} 超限: {size} > {cap} 字节")
                check_encoding_and_toc(f, rel, check_toc=(f.suffix == ".md"))

    # 维护区也检查编码与换行（不计入运行期体积上限）
    maint = ROOT / "维护"
    if maint.exists():
        for f in sorted(maint.rglob("*")):
            if not f.is_file() or "__pycache__" in f.parts:
                continue
            if f.suffix in TEXT_EXTS:
                rel = f.relative_to(ROOT).as_posix()
                check_encoding_and_toc(f, rel, check_toc=False)

    if total > cfg["total_max"]:
        failures.append(f"[SG-3] 全库运行期合计超限: {total} > {cfg['total_max']} 字节")

    return rows, total, cfg["total_max"], failures


def main():
    quiet = "--quiet" in sys.argv
    rows, total, total_max, failures = check()
    if not quiet:
        for rel, size, cap in rows:
            mark = "OK  " if size <= cap else "OVER"
            print(f"{mark} {size:>7} / {cap:>7}  {rel}")
        print(f"---- 运行期文件数: {len(rows)} | 合计体积: {total} / {total_max} 字节")
    if failures:
        for item in failures:
            print(f"FAIL {item}")
        print(f"结论: FAIL（{len(failures)} 项）")
        sys.exit(1)
    print("结论: PASS")


if __name__ == "__main__":
    main()
