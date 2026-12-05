# -*- coding: utf-8 -*-
"""确定性检查执行器。

读取 审查层/确定性检查清单.md：
- 规则表（L 编号）：逐条扫描正文并列出候选命中，不替代语义审查。
- 跨章统计表（T 编号）：`--cross` 模式输出类别趋势、相邻两章与三章以上复读候选。
- 路径参数可含 `*`、`?`、`[]` 通配符；引号包裹的模式由脚本展开并去重。

用法：
  python 审查层/确定性检查.py <正文文件|-> [更多文件]   单文件候选检查（- 表示标准输入）
  python 审查层/确定性检查.py --cross <正文文件>...       跨章统计（按章号自然排序）
退出码：单文件模式 0 无「高」级命中，1 存在「高」级命中，2 用法或读取错误；跨章模式恒为 0。
当前规则表不默认产生「高」级命中（见清单第三节），因此单文件模式实际返回 0 或 2；保留 1 是为后续结构化事实规则预留。
本脚本只读，不改写任何文件。机检通过不代表正文合格。
"""
import glob
import io
import os
import re
import sys
from pathlib import Path

sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

RULES_FILE = Path(__file__).resolve().parent / "确定性检查清单.md"
ROW = re.compile(r"^\|\s*L\d+\s*\|")
CAT_ROW = re.compile(r"^\|\s*T\d+\s*\|")
SPLIT = re.compile(r"(?<!\\)\|")
QUOTES = re.compile(r"「[^」]*」|『[^』]*』|“[^”]*”|‘[^’]*’")
NARR_ONLY = {"L01", "L02", "L03", "L14"}
WINDOW = 8
SHINGLE = 12
OVERLAP_MIN = SHINGLE // 2
REPEAT_FILES = 3
TOP_REPEATS = 10
ADJACENT_PER_PAIR = 3
ADJACENT_TOP_REPEATS = 10


def _cells(line):
    return [c.strip() for c in SPLIT.split(line.strip())[1:-1]]


def load_rules():
    rules = []
    for line in RULES_FILE.read_text(encoding="utf-8").splitlines():
        if not ROW.match(line):
            continue
        cells = _cells(line)
        if len(cells) < 5:
            continue
        rid, name, sev, pat = cells[0], cells[1], cells[2], cells[3].replace("\\|", "|")
        rules.append((rid, name, sev, re.compile(pat)))
    return rules


def load_categories():
    cats = []
    for line in RULES_FILE.read_text(encoding="utf-8").splitlines():
        if not CAT_ROW.match(line):
            continue
        cells = _cells(line)
        if len(cells) < 4:
            continue
        cid, name, pat = cells[0], cells[1], cells[2].replace("\\|", "|")
        cats.append((cid, name, re.compile(pat)))
    return cats


def scan(path, rules):
    if str(path) == "-":
        lines = sys.stdin.read().splitlines()
        display_name = "<stdin>"
    else:
        lines = path.read_text(encoding="utf-8").splitlines()
        display_name = str(path)
    narr_lines = [QUOTES.sub(lambda m: " " * len(m.group(0)), ln) for ln in lines]
    print(f"== {display_name}")
    counts = {"高": 0, "中": 0, "信息": 0}
    for rid, name, sev, rx in rules:
        hits = []
        target_lines = narr_lines if rid in NARR_ONLY else lines
        for no, (text, orig) in enumerate(zip(target_lines, lines), 1):
            for m in rx.finditer(text):
                hits.append((no, m.group(0), orig.strip()[:60]))
        if not hits:
            continue
        counts[sev] = counts.get(sev, 0) + len(hits)
        if sev == "信息":
            print(f"  [信息] {rid} {name}：{len(hits)} 处（人工复核）")
            continue
        print(f"  [{sev}] {rid} {name}：{len(hits)} 处")
        for no, s, snippet in hits[:20]:
            print(f"      第 {no} 行「{s}」 ｜ {snippet}")
    print(f"  合计：高 {counts['高']}｜中 {counts['中']}｜信息 {counts['信息']}")
    return counts["高"]


def _plain(text):
    return re.sub(r"[^\u4e00-\u9fffA-Za-z0-9]", "", text)


def _overlap(a, b):
    for s in range(1, SHINGLE - OVERLAP_MIN + 1):
        if a[s:] == b[:SHINGLE - s] or b[s:] == a[:SHINGLE - s]:
            return True
    return False


def _chapter_key(path):
    parts = re.split(r"(\d+)", path.name)
    return tuple((0, int(part)) if part.isdigit() else (1, part) for part in parts)


def _expand_paths(args):
    paths = []
    seen = set()
    for arg in args:
        if glob.has_magic(arg):
            matches = [Path(p) for p in glob.glob(arg)]
            if not matches:
                raise OSError(f"路径模式没有匹配文件：{arg}")
        else:
            matches = [Path(arg)]
        for path in sorted(matches, key=_chapter_key):
            if str(path) != "-" and not path.is_file():
                raise OSError(f"文件不存在或不是普通文件：{path}")
            key = os.path.normcase(str(path.resolve()))
            if key not in seen:
                seen.add(key)
                paths.append(path)
    return paths


def cross(paths, cats):
    paths = sorted(paths, key=_chapter_key)
    texts = [p.read_text(encoding="utf-8") for p in paths]
    names = [p.stem for p in paths]
    per_file = []
    for text in texts:
        hit = {}
        for cid, _, rx in cats:
            hit[cid] = len(rx.findall(text))
        per_file.append(hit)
    print(f"== 跨章统计：{len(paths)} 章")
    print("  单章类别密度（每千字命中数）：")
    for name, text, hit in zip(names, texts, per_file):
        kchars = max(len(_plain(text)) / 1000, 0.001)
        parts = " ".join(f"{cid}:{hit[cid] / kchars:.1f}" for cid, _, _ in cats)
        print(f"    {name}：{parts}")
    if len(paths) >= WINDOW:
        print(f"  {WINDOW} 章窗口类别覆盖（仅供观察，不作合格判定）：")
        for start in range(len(paths) - WINDOW + 1):
            covered = {cid for cid, _, _ in cats
                       if any(per_file[i][cid] for i in range(start, start + WINDOW))}
            note = "（仅作观察，不作合格判定）"
            print(f"    第 {start + 1}–{start + WINDOW} 章：{len(covered)} 类{note}")
    else:
        covered = {cid for cid, _, _ in cats if any(h[cid] for h in per_file)}
        print(f"  全部章节覆盖：{len(covered)} 类（不足 {WINDOW} 章，窗口统计跳过）")
    seen = {}
    gram_sets = []
    for name, text in zip(names, texts):
        plain = _plain(text)
        grams = {plain[i:i + SHINGLE] for i in range(len(plain) - SHINGLE + 1)}
        gram_sets.append(grams)
        for g in grams:
            seen.setdefault(g, set()).add(name)
    repeats = [(g, sorted(fs)) for g, fs in seen.items() if len(fs) >= REPEAT_FILES]
    repeats.sort(key=lambda x: (-len(x[1]), x[0]))
    kept = []
    for g, fs in repeats:
        if any(_overlap(g, k) for k, _ in kept):
            continue
        kept.append((g, fs))
        if len(kept) >= TOP_REPEATS:
            break
    print(f"  跨 {REPEAT_FILES} 章以上重复的 {SHINGLE} 字片段（句式复读候选，相邻重叠已合并，取前 {TOP_REPEATS}）：")
    if not kept:
        print("    无")
    for g, fs in kept:
        print(f"    「{g}」 出现于 {len(fs)} 章：{', '.join(fs)}")
    if len(repeats) > TOP_REPEATS:
        print("    另有跨章重复候选未展开；命中须回读并列原文，不自动判错")

    high_frequency = {g for g, _ in repeats}
    adjacent = []
    adjacent_omitted = False
    for i in range(len(paths) - 1):
        candidates = sorted((gram_sets[i] & gram_sets[i + 1]) - high_frequency)
        pair_kept = []
        for g in candidates:
            if any(_overlap(g, k) for k in pair_kept):
                continue
            pair_kept.append(g)
            if len(pair_kept) >= ADJACENT_PER_PAIR:
                break
        if len(pair_kept) < len(candidates):
            adjacent_omitted = True
        for g in pair_kept:
            if len(adjacent) < ADJACENT_TOP_REPEATS:
                adjacent.append((g, names[i], names[i + 1]))
            else:
                adjacent_omitted = True
    print(f"  相邻两章重复的 {SHINGLE} 字片段（仅供回读，每对最多 {ADJACENT_PER_PAIR} 条、共 {ADJACENT_TOP_REPEATS} 条）：")
    if not adjacent:
        print("    无")
    for g, left, right in adjacent:
        print(f"    「{g}」 出现于相邻章：{left} ↔ {right}")
    if adjacent_omitted:
        print("    另有相邻候选未展开；命中须回读并列原文，不自动判错")
    return 0


def main():
    args = sys.argv[1:]
    if not args:
        print("用法：python 审查层/确定性检查.py <正文文件|-> [更多文件]（- 表示标准输入）\n"
              "      python 审查层/确定性检查.py --cross <正文文件>...")
        return 2
    try:
        if args[0] == "--cross":
            paths = _expand_paths(args[1:])
            if not paths:
                print("--cross 需要至少一个正文文件")
                return 2
            if any(str(p) == "-" for p in paths):
                print("--cross 不支持标准输入（-），请给出正文文件路径", file=sys.stderr)
                return 2
            return cross(paths, load_categories())
        rules = load_rules()
        high = 0
        for path in _expand_paths(args):
            high += scan(path, rules)
        return 1 if high else 0
    except (OSError, UnicodeError, re.error) as exc:
        print(f"读取或规则错误：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
