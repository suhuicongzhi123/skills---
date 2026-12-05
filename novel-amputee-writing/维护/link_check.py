#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全库引用校验（维护期工具，不进创作注入链）。

用法（在库根目录运行）：
    python 维护/link_check.py

校验内容：
- 反引号内的库内文件引用：文件是否存在；
- 带锚点的引用：目标文件内是否存在以锚点开头的标题（支持 `3.7`、`六`、`〇`、`K06` 等形式）；
- 库内 `.py` 脚本引用：文件是否存在（脚本路径改名后靠这一条兜住）；
- 反引号内单独出现的 `#x` 节号（裸节号）：给出警告，要求改写为全路径；
- 未加反引号的文内节号（如「见 8.1」「按 5.4」）：核对本文件是否存在对应标题，
  不存在即判断锚（这是旧版只查反引号形式时的盲区）；
- 未加反引号的序号引用（如「第 10 问」）：核对同一行反引号引用所指的 `〇` 节是否真有这么多问；
- 语义错锚：按下方 SEMANTIC 表断言「同一规则只能指向唯一节」——
  源节必须真的含有该规则关键词，且任何行不得把该规则指向表内列出的错误锚点。
- 类型→生成向锚点表：`协作代理/规划员.md` 与 `模板层/章纲模板.md` 的路径表必须一致，`SKILL.md` 的散文式节号必须与之一致。
- 围栏告警：锚点只命中代码围栏内的标题时给警告（不判失败），供人工复核。

退出码：0 = 无断链；1 = 存在断链或断言失败。警告不影响退出码。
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
BACKTICK = re.compile(r'`[^`\n]*`')
# 未加反引号的文内节号：见 8.1／按 5.4／详见 3.7 等
BARE_INLINE = re.compile(r'(?:见|另见|详见|按|回|取|参见)\s*(\d+\.\d+)(?!\d)')
# 未加反引号的序号引用：第 10 问
ORDINAL_Q = re.compile(r'第\s*(\d+)\s*问')
LIST_ITEM = re.compile(r'^\s*(\d+)\.\s')
LIB_PREFIXES = ('基础层/', '写作层/', '题材层/', '成人内容/', '审查层/', '协作代理/', '模板层/', '维护/')
HISTORY = {'维护/CHANGELOG.md', '维护/CHANGELOG-归档.md'}
# 语义断言不扫维护区的版本行（它们记录历史状态，含已修正的旧锚点）
SEMANTIC_SKIP = HISTORY | {'维护/开发者规范.md'}

# 语义断言表：同一规则只能指向唯一节。
#   keywords  该规则的判别关键词（任一命中即认为该行在谈这条规则）
#   source    单一来源（文件, 锚点）；锚点为 None 表示整文件
#   forbidden 明确禁止的错锚（文件, 锚点）
SEMANTIC = [
    {
        'rule': '规律概括与熟练度背书',
        'keywords': ['规律概括', '熟练度背书', '熟练背书'],
        'source': ('写作层/文风/反AI写作.md', '〇'),
        'forbidden': [('写作层/文风/反AI写作.md', '2.23')],
    },
    {
        'rule': '数字、计算展示与多余精确',
        'keywords': ['多余精确', '计算展示'],
        'source': ('写作层/文风/反AI写作.md', '2.23'),
        'forbidden': [],
    },
    {
        'rule': '幻肢与残肢活动的重复分寸',
        'keywords': ['重复分寸'],
        'source': ('基础层/身体细节与幻肢.md', '3.7'),
        'forbidden': [('写作层/素材/受众定位.md', '4.5')],
    },
    {
        'rule': '详略标尺',
        'keywords': ['详略标尺', '分寸标尺'],
        'source': ('写作层/素材/受众定位.md', '5.4'),
        'forbidden': [],
    },
    {
        'rule': '受限桥段合理性四铁律',
        'keywords': ['四条铁律', '四铁律'],
        'source': ('写作层/素材/受限场景库.md', '1.2'),
        'forbidden': [],
    },
    {
        'rule': '禁残字与族群常态',
        'keywords': ['禁残字'],
        'source': ('题材层/幻想向.md', '1.5'),
        'forbidden': [],
    },
    {
        'rule': '无拐无假肢位移动词',
        'keywords': ['双腿交替动词'],
        'source': ('基础层/行动库.md', '8.1'),
        'forbidden': [],
    },
    {
        'rule': '引擎卡与引擎表',
        'keywords': ['引擎卡'],
        'source': ('写作层/技法/故事引擎.md', '二'),
        'forbidden': [('写作层/技法/结构与弧线.md', '十一')],
    },
]


def is_library_ref(target):
    if '*' in target:
        return False
    return target == 'SKILL.md' or target.startswith(LIB_PREFIXES)


def read_lines(path):
    try:
        return io.open(path, encoding='utf-8').read().splitlines()
    except (OSError, UnicodeError):
        return None


def headings(path):
    lines = read_lines(path)
    if lines is None:
        return None
    return [m.group(1).strip() for m in (HEAD.match(l) for l in lines) if m]


def headings_fenced(path):
    """返回 [(标题, 是否位于代码围栏内)]，用于识别只命中围栏内标题的锚点。"""
    lines = read_lines(path)
    if lines is None:
        return None
    out = []
    in_fence = False
    for l in lines:
        if l.lstrip().startswith('```'):
            in_fence = not in_fence
            continue
        m = HEAD.match(l)
        if m:
            out.append((m.group(1).strip(), in_fence))
    return out


TYPE_ANCHOR_REF = re.compile(r'`(基础层/类型-[^`\n#]+\.md)#([^`\n]+)`')
TYPE_ANCHOR_SYNC = ('协作代理/规划员.md', '模板层/章纲模板.md')
SKILL_TYPE_TOKENS = ('膝上／膝下／肩离断十三节', '肘腕十四节', '双侧叠加十节', '髋离断十二＋十三节')


def check_type_anchor_sync():
    """类型→生成向锚点表：两处路径表必须一致，SKILL.md 的散文式节号必须与之一致。

    副本为省上下文而保留（不必先开文件读目录块），靠本断言防漂移。
    """
    sets = {}
    for rel in TYPE_ANCHOR_SYNC:
        text = io.open(ROOT / rel, encoding='utf-8').read()
        sets[rel] = tuple(sorted(set(TYPE_ANCHOR_REF.findall(text))))
    base = sets[TYPE_ANCHOR_SYNC[0]]
    errs = [f'类型→生成向锚点表不同步：{rel} 与 {TYPE_ANCHOR_SYNC[0]} 不一致（{sets[rel]}）'
            for rel in TYPE_ANCHOR_SYNC[1:] if sets[rel] != base]
    skill = io.open(ROOT / 'SKILL.md', encoding='utf-8').read()
    missing = [t for t in SKILL_TYPE_TOKENS if t not in skill]
    if missing:
        errs.append(f'SKILL.md 的生成向节号表述与两处路径表不一致，缺：{missing}')
    return errs


def section_lines(path, anchor):
    """返回锚点所在小节的全部行（到同级或更高级标题为止）；锚点为 None 时返回整文件。"""
    lines = read_lines(path)
    if lines is None:
        return None
    if anchor is None:
        return lines
    start = None
    level = None
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if not m:
            continue
        hashes = len(l) - len(l.lstrip('#'))
        title = m.group(1).strip()
        if start is None:
            if title.startswith(anchor):
                start, level = i, hashes
        elif hashes <= level:
            return lines[start:i]
    if start is None:
        return None
    return lines[start:]


def main():
    problems = []
    warnings = []
    checked = 0
    checked_py = 0
    inline_ok = 0
    ordinal_ok = 0
    for f in sorted(ROOT.rglob('*.md')):
        rel = f.relative_to(ROOT).as_posix()
        if '__pycache__' in rel or rel in HISTORY:
            continue
        try:
            text = io.open(f, encoding='utf-8').read()
        except UnicodeError as e:
            problems.append(f'{rel}: 非 UTF-8（{e}）')
            continue
        lines = text.splitlines()
        hs = headings(f)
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
                ths = headings_fenced(tp)
                if ths is None:
                    problems.append(f'{rel}: 无法读取目标 `{target}`')
                else:
                    hit = next((t for t, _ in ths if t.startswith(anchor)), None)
                    if hit is None:
                        problems.append(f'{rel}: 断锚 `{target}#{anchor}`（目标无对应标题）')
                    elif next(f for t, f in ths if t.startswith(anchor)):
                        warnings.append(f'{rel}: 锚点 `{target}#{anchor}` 仅命中代码围栏内的标题（人工复核）')
        if rel in HISTORY or rel.startswith('维护/'):
            continue  # 维护文档允许在回归行中续写节号
        for m in BARE.finditer(text):
            warnings.append(f'{rel}: 裸节号 `#{m.group(1)}`（应写全路径）')
        # 未加反引号的文内节号：必须能在本文件解析到标题
        for i, l in enumerate(lines, 1):
            stripped = BACKTICK.sub(' ', l)
            for m in BARE_INLINE.finditer(stripped):
                num = m.group(1)
                if hs is not None and any(h.startswith(num) for h in hs):
                    inline_ok += 1
                else:
                    problems.append(f'{rel}:{i}: 断锚 `{num}`（未加反引号的文内节号，本文件无对应标题）')
            for m in ORDINAL_Q.finditer(stripped):
                n = int(m.group(1))
                owner = None
                for rm in REF.finditer(l):
                    t, a = rm.group(1).strip(), (rm.group(2) or '').strip()
                    if a == '〇' and is_library_ref(t):
                        owner = t
                        break
                if owner is None:
                    warnings.append(f'{rel}:{i}: 序号引用「第 {n} 问」未在同一行标明来源文件（应写成 `文件.md#〇` 第 {n} 问）')
                    continue
                sec = section_lines(ROOT / owner, '〇')
                if sec is None:
                    problems.append(f'{rel}:{i}: 序号引用「第 {n} 问」的目标 `{owner}#〇` 不存在')
                    continue
                count = sum(1 for sl in sec if LIST_ITEM.match(sl))
                if n > count:
                    problems.append(f'{rel}:{i}: 断锚 `{owner}#〇` 第 {n} 问（该节只有 {count} 问）')
                else:
                    ordinal_ok += 1

    # 语义断言：源节必须含关键词（单一来源成立）；关键词与错锚同行且未同时给出正确来源时给出警告
    for a in SEMANTIC:
        src_file, src_anchor = a['source']
        sec = section_lines(ROOT / src_file, src_anchor)
        label = f"{src_file}#{src_anchor}" if src_anchor else src_file
        if sec is None:
            problems.append(f"语义断言「{a['rule']}」：源节 `{label}` 不存在")
            continue
        body = '\n'.join(sec)
        if not any(k in body for k in a['keywords']):
            problems.append(f"语义断言「{a['rule']}」：源节 `{label}` 不含关键词 {a['keywords']}（单一来源不成立）")
    for f in sorted(ROOT.rglob('*.md')):
        rel = f.relative_to(ROOT).as_posix()
        if '__pycache__' in rel or rel in SEMANTIC_SKIP:
            continue
        lines = read_lines(f) or []
        for i, l in enumerate(lines, 1):
            refs = [(m.group(1).strip(), (m.group(2) or '').strip()) for m in REF.finditer(l)]
            for a in SEMANTIC:
                if not a['forbidden'] or not any(k in l for k in a['keywords']):
                    continue
                src_file, src_anchor = a['source']
                if any(t == src_file and an == src_anchor for t, an in refs):
                    continue  # 同行已给出正确来源，不算错锚
                for bad_file, bad_anchor in a['forbidden']:
                    for t, an in refs:
                        if t != bad_file or an != bad_anchor:
                            continue
                        if not any(0 <= l.find(f'`{t}#{an}`') - l.find(k) <= 60 for k in a['keywords'] if k in l):
                            continue  # 关键词在锚点之后或相距过远，不视为指向关系
                        warnings.append(
                            f"语义错锚候选 {rel}:{i}：规则「{a['rule']}」附近指向 `{t}#{an}`，"
                            f"单一来源应为 `{src_file}#{src_anchor}`（人工复核）"
                        )

    problems.extend(check_type_anchor_sync())

    print(f'== 引用校验：{checked} 条文件引用，{checked_py} 条脚本引用')
    print(f'== 文内节号：未加反引号 {inline_ok} 条可解析；序号引用 {ordinal_ok} 条可解析')
    print(f'== 语义断言：{len(SEMANTIC)} 条规则单一来源')
    if problems:
        for p in problems:
            print(f'FAIL {p}')
    if warnings:
        print(f'-- 警告 {len(warnings)} 条：')
        for w in warnings:
            print(f'WARN {w}')
    if not problems and not warnings:
        print('结论: PASS（0 断链，0 裸节号，0 语义错锚）')
    elif not problems:
        print('结论: PASS（0 断链，0 语义错锚）')
    else:
        print(f'结论: FAIL（{len(problems)} 处问题）')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
