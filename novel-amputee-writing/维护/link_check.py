#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全库引用、标题连续性与单一来源校验（v30.0.0 维护期工具）。

用法（在库根目录运行）：
    python 维护/link_check.py

校验内容：
  1. 反引号内的库内 `.md` 文件引用与 `#锚点` 是否真实存在；
  2. 库内 `.py` 脚本路径引用是否真实存在；
  3. 裸节号 `#x` 警告（要求改写为完整路径）；
  4. 运行期 `.md` 文件的 `## 一、...` 与 `### 1.1 ...` 标题编号是否连续（零跳号校验）；
  5. 核心单一来源规则语义断言（确保关键规则只在唯一源节落地）。

退出码：0 = PASS；1 = FAIL。
"""
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = re.compile(r"`([^`\n]*?\.md)(?:#([^`\n]+))?`")
PYREF = re.compile(r"(?:基础层|写作层|题材层|成人内容|审查层|协作代理|模板层|维护)/[^`\s\"'<>{}*]+\.py")
BARE = re.compile(r"`#([0-9]+(?:\.[0-9]+)?|[一二三四五六七八九十]+)`")
HEAD = re.compile(r"^(#{1,6})\s*(.+?)\s*$")
H2_CN = re.compile(r"^([一二三四五六七八九十]+)、")
H3_NUM = re.compile(r"^(\d+)\.(\d+)\s+")

CN_NUM = {
    "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
    "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
    "十一": 11, "十二": 12,
}

LIB_PREFIXES = (
    "基础层/", "写作层/", "题材层/", "成人内容/",
    "审查层/", "协作代理/", "模板层/", "维护/",
)
HISTORY = {"维护/CHANGELOG.md", "维护/CHANGELOG-归档.md"}
SKIP_SCAN_REFS = HISTORY | {"维护/评测/场景/README.md"}

# v30.0.0 核心单一来源语义断言表
SEMANTIC = [
    {
        "rule": "受众心动机理与详略两档",
        "keywords": ["读者即观看者", "过场", "重场"],
        "source": ("写作层/受众与看点.md", "三"),
    },
    {
        "rule": "六类专项授权清单",
        "keywords": ["六类专项偏好", "显式授权"],
        "source": ("写作层/恋物与感官镜头.md", "4.2"),
    },
    {
        "rule": "元语言防照搬多风格对照",
        "keywords": ["腾出一只手", "一下一下跳过去"],
        "source": ("写作层/对话与文风.md", "四"),
    },
    {
        "rule": "全族天生构型与禁残字隔离区",
        "keywords": ["全族天生构型", "两种种族身体基准"],
        "source": ("题材层/幻想与特殊种族.md", "二"),
    },
    {
        "rule": "拐杖日常精准松绑",
        "keywords": ["轻物", "反物理"],
        "source": ("基础层/辅具使用.md", "二"),
    },
]


def is_library_ref(target: str) -> bool:
    if "*" in target or "<" in target or ">" in target:
        return False
    return target == "SKILL.md" or target.startswith(LIB_PREFIXES)


def read_lines(path: Path):
    try:
        return io.open(path, encoding="utf-8").read().splitlines()
    except (OSError, UnicodeError):
        return None


def headings_fenced(path: Path):
    lines = read_lines(path)
    if lines is None:
        return None
    out = []
    in_fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        m = HEAD.match(line)
        if m:
            out.append((len(m.group(1)), m.group(2).strip(), in_fence))
    return out


def section_lines(path: Path, anchor: str):
    lines = read_lines(path)
    if lines is None:
        return None
    start = None
    level = None
    for idx, line in enumerate(lines):
        m = HEAD.match(line)
        if not m:
            continue
        hashes = len(m.group(1))
        title = m.group(2).strip()
        if start is None:
            if title.startswith(anchor):
                start, level = idx, hashes
        elif hashes <= level:
            return lines[start:idx]
    if start is None:
        return None
    return lines[start:]


def check_heading_sequence(path: Path, rel: str) -> list:
    """校验运行期文档 H2 中文编号与 H3 数字编号连续无跳号。"""
    errs = []
    hs = headings_fenced(path)
    if hs is None:
        return errs
    h2_expected = 1
    current_h2 = 0
    h3_expected = 1
    for level, title, in_fence in hs:
        if in_fence:
            continue
        if level == 2:
            m = H2_CN.match(title)
            if m and m.group(1) in CN_NUM:
                val = CN_NUM[m.group(1)]
                if val != h2_expected:
                    errs.append(f"{rel}: H2 跳号「{title}」（期望第 {h2_expected} 节）")
                current_h2 = val
                h2_expected = val + 1
                h3_expected = 1
        elif level == 3:
            m = H3_NUM.match(title)
            if m and current_h2 > 0:
                major, minor = int(m.group(1)), int(m.group(2))
                if major != current_h2 or minor != h3_expected:
                    errs.append(
                        f"{rel}: H3 编号不连续「{title}」（期望 {current_h2}.{h3_expected}）"
                    )
                h3_expected = minor + 1
    return errs


def main() -> int:
    problems = []
    warnings = []
    checked_md = 0
    checked_py = 0

    for f in sorted(ROOT.rglob("*.md")):
        rel = f.relative_to(ROOT).as_posix()
        if "__pycache__" in rel or rel in HISTORY:
            continue
        # 冻结评测题面与历史版本评测报告保留历史快照，不按新路径判失败
        if rel.startswith(("维护/评测/题面/", "维护/评测/报告/")):
            continue
        try:
            text = io.open(f, encoding="utf-8").read()
        except UnicodeError as exc:
            problems.append(f"{rel}: 非 UTF-8（{exc}）")
            continue

        # 1. 校验脚本路径
        for m in PYREF.finditer(text):
            target = m.group(0)
            checked_py += 1
            if not (ROOT / target).exists():
                problems.append(f"{rel}: 断链 `{target}`（脚本不存在）")

        # 2. 校验 md 与锚点
        for m in REF.finditer(text):
            target, anchor = m.group(1).strip(), (m.group(2) or "").strip()
            if target.startswith(("http://", "https://")) or not is_library_ref(target):
                continue
            if "{" in target or "}" in target:
                continue
            checked_md += 1
            tp = ROOT / target
            if not tp.exists():
                problems.append(f"{rel}: 断链 `{target}`（文件不存在）")
                continue
            if anchor:
                ths = headings_fenced(tp)
                if ths is None:
                    problems.append(f"{rel}: 无法读取目标 `{target}`")
                else:
                    hit = next(((t, in_f) for _, t, in_f in ths if t.startswith(anchor)), None)
                    if hit is None:
                        problems.append(f"{rel}: 断锚 `{target}#{anchor}`（目标无对应标题）")
                    elif hit[1]:
                        warnings.append(f"{rel}: 锚点 `{target}#{anchor}` 仅命中代码围栏内标题")

        # 3. 裸节号与标题连续性（仅扫运行期文件）
        if not rel.startswith("维护/"):
            for m in BARE.finditer(text):
                warnings.append(f"{rel}: 裸节号 `#{m.group(1)}`（应写全路径）")
            problems.extend(check_heading_sequence(f, rel))

    # 4. 语义单一来源断言
    for item in SEMANTIC:
        src_file, src_anchor = item["source"]
        sec = section_lines(ROOT / src_file, src_anchor)
        label = f"{src_file}#{src_anchor}"
        if sec is None:
            problems.append(f"语义断言「{item['rule']}」：源节 `{label}` 不存在")
            continue
        body = "\n".join(sec)
        if not any(k in body for k in item["keywords"]):
            problems.append(f"语义断言「{item['rule']}」：源节 `{label}` 缺少预期关键词 {item['keywords']}")

    print(f"== 引用校验：{checked_md} 条文档引用，{checked_py} 条脚本引用")
    print(f"== 语义单一来源断言：{len(SEMANTIC)} 条")
    for p in problems:
        print(f"FAIL {p}")
    if warnings:
        print(f"-- 警告 {len(warnings)} 条：")
        for w in warnings:
            print(f"WARN {w}")

    if not problems and not warnings:
        print("结论: PASS（0 断链，0 断锚，0 跳号，0 裸节号）")
        return 0
    if not problems:
        print("结论: PASS（0 断链，0 断锚，0 跳号）")
        return 0
    print(f"结论: FAIL（{len(problems)} 处问题）")
    return 1


if __name__ == "__main__":
    sys.exit(main())
