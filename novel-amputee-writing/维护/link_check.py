#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全库引用校验（维护期工具，不进创作注入链）。

用法（在库根目录运行）：
    python 维护/link_check.py

校验内容：
- 反引号内的库内文件引用：文件是否存在；
- 带锚点的引用：目标文件内是否存在以锚点开头的标题（支持 `3.7`、`六`、`〇`、`K06` 等形式）；
- 库内 `.py` 脚本引用：文件是否存在（脚本路径改名后靠这一条兜住）；
- 反引号内单独出现的 `#x` 节号（裸节号）：给出警告，要求改写为全路径。

退出码：0 = 无断链；1 = 存在断链。警告不影响退出码。
"""
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = re.compile(r'`([^`\n]*?\.md)(?:#([^`\n]+))?`')
PYREF = re.compile(r'(?:基础层|写作层|题材层|成人内容|审查层|协作代理|模板层|维护)/[^`\s"\'<>{}*]+\.py')
BARE = re.compile(r'`#([0-9]+(?:\.[0-9]+)?|[一二三四五六七八九十〇]+)`')
HEAD = re.compile(r'#{1,6}\s*(.*)$')
LIB_PREFIXES = ('基础层/', '写作层/', '题材层/', '成人内容/', '审查层/', '协作代理/', '模板层/', '维护/')
HISTORY = {'维护/CHANGELOG.md', '维护/CHANGELOG-归档.md'}


def is_library_ref(target):
    if '*' in target:
        return False
    return target == 'SKILL.md' or target.startswith(LIB_PREFIXES)


def headings(path):
    try:
        text = io.open(path, encoding='utf-8').read()
    except (OSError, UnicodeError):
        return None
    return [m.group(1).strip() for m in (HEAD.match(l) for l in text.splitlines()) if m]


def main():
    problems = []
    warnings = []
    checked = 0
    checked_py = 0
    for f in sorted(ROOT.rglob('*.md')):
        rel = f.relative_to(ROOT).as_posix()
        if '__pycache__' in rel or rel in HISTORY:
            continue
        try:
            text = io.open(f, encoding='utf-8').read()
        except UnicodeError as e:
            problems.append(f'{rel}: 非 UTF-8（{e}）')
            continue
        for m in PYREF.finditer(text):
            target = m.group(0)
            checked_py += 1
            if not (ROOT / target).exists():
                problems.append(f'{rel}: 断链 `{target}`（文件不存在）')
        for m in REF.finditer(text):
            target, anchor = m.group(1).strip(), (m.group(2) or '').strip()
            if target.startswith(('http://', 'https://')) or not is_library_ref(target):
                continue
            if '{' in target or '}' in target:
                continue  # 模板占位路径不校验
            checked += 1
            tp = ROOT / target
            if not tp.exists():
                problems.append(f'{rel}: 断链 `{target}#{anchor}`（文件不存在）')
                continue
            if anchor:
                hs = headings(tp)
                if hs is None:
                    problems.append(f'{rel}: 无法读取目标 `{target}`')
                elif not any(h.startswith(anchor) for h in hs):
                    problems.append(f'{rel}: 断锚 `{target}#{anchor}`（目标无对应标题）')
        if rel in HISTORY or rel.startswith('维护/'):
            continue  # 维护文档允许在回归行中续写节号
        for m in BARE.finditer(text):
            warnings.append(f'{rel}: 裸节号 `#{m.group(1)}`（应写全路径）')

    print(f'== 引用校验：{checked} 条文件引用，{checked_py} 条脚本引用')
    if problems:
        for p in problems:
            print(f'FAIL {p}')
    if warnings:
        print(f'-- 警告 {len(warnings)} 条：')
        for w in warnings:
            print(f'WARN {w}')
    if not problems and not warnings:
        print('结论: PASS（0 断链，0 裸节号）')
    elif not problems:
        print('结论: PASS（0 断链）')
    else:
        print(f'结论: FAIL（{len(problems)} 处断链）')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
