#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""子代理窗口的唯一算法。创作流程用，不进正文。

已知全书章数：
    python 维护/subagent_window.py --n 30

章数未定，只开当前这一段。写作与审查必须写对方当前段结束章，对方还没有结束章时写 0；
规划窗口不参与错开，不写 --other-end：
    python 维护/subagent_window.py --open writer --at 1 --other-end 0
    python 维护/subagent_window.py --open reviewer --at 6 --other-end 8
    python 维护/subagent_window.py --open planner --at 21

用户已确定全书停在某章。尾段短于下限时加 --prev-start，由脚本判定并进还是新开：
    python 维护/subagent_window.py --open writer --at 25 --other-end 20 --end 30
    python 维护/subagent_window.py --open writer --at 27 --other-end 25 --end 30 --prev-start 22

写作与审查都在同一章结束后还要续写（此时 --open 会报错）：
    python 维护/subagent_window.py --extend --writer-start 33 --writer-end 40 --reviewer-start 36 --reviewer-end 40

自检：
    python 维护/subagent_window.py --check
"""
import argparse
import sys

SIDES = {
    "writer": ("写作", 8, 5, 10),
    "reviewer": ("审查", 5, 3, 7),
    "planner": ("规划", 20, 15, 30),
}
ORDER = ("writer", "reviewer", "planner")


def spec(side):
    return SIDES[side]


def other_side(side):
    """写作与审查互相错开；规划窗口独立，不参与错开。"""
    if side == "writer":
        return "reviewer"
    if side == "reviewer":
        return "writer"
    return None


def switches(segs):
    if len(segs) <= 1:
        return set()
    return {end for _, end in segs[:-1]}


def open_segment(side, at, other_end, book_end):
    _, default, lo, hi = spec(side)
    remain = None if book_end is None else book_end - at + 1
    if remain is not None and remain < 1:
        raise SystemExit("末章早于起始章")
    if remain is not None and remain <= hi:
        return at, book_end
    if remain is not None and remain < default + lo:
        end = at + (remain - lo) - 1
    else:
        end = at + default - 1
    if other_end and end == other_end and (book_end is None or end < book_end):
        shortened = end - at
        if shortened >= lo:
            end = at + shortened - 1
    return at, end


def absorb(segs, side, book_end):
    _, _, lo, hi = spec(side)
    if len(segs) < 2 or book_end < lo:
        return segs
    start, end = segs[-1]
    if end != book_end or (end - start + 1) >= lo:
        return segs
    prev_start, _ = segs[-2]
    if book_end - prev_start + 1 <= hi:
        segs[-2] = (prev_start, book_end)
        segs.pop()
    return segs


def plan(n):
    segs = {side: [] for side in ORDER}
    ends = {side: 0 for side in ORDER}
    chapter = 1
    while chapter <= n:
        for side in ORDER:
            if chapter > ends[side]:
                mate = other_side(side)
                other_end = None if mate is None else ends[mate]
                segs[side].append(open_segment(side, chapter, other_end, n))
                segs[side] = absorb(segs[side], side, n)
                ends[side] = segs[side][-1][1]
        chapter += 1
    return segs["writer"], segs["reviewer"], segs["planner"]


def fmt_range(segs):
    return "，".join(f"{a}-{b}" for a, b in segs)


def check_plan(n, writer, reviewer, planner):
    errors = []

    def cover(segs, name, lo, hi):
        if not segs or segs[0][0] != 1 or segs[-1][1] != n:
            errors.append(f"{name} 没有覆盖 1-{n}")
            return
        prev = 0
        for start, end in segs:
            if start != prev + 1 or end < start:
                errors.append(f"{name} 衔接断开 {start}-{end}")
            length = end - start + 1
            if not (len(segs) == 1 and n < lo) and (length < lo or length > hi):
                errors.append(f"{name} 长度 {length}（{start}-{end}）")
            prev = end

    cover(writer, "写作", 5, 10)
    cover(reviewer, "审查", 3, 7)
    cover(planner, "规划", 15, 30)
    shared = switches(writer) & switches(reviewer)
    if shared:
        errors.append(f"写作与审查共同换人章 {sorted(shared)}")
    return errors


def plan_unknown(limit):
    segs = {side: [] for side in ORDER}
    ends = {side: 0 for side in ORDER}
    chapter = 1
    while any(ends[side] < limit for side in ORDER):
        for side in ORDER:
            if chapter > ends[side]:
                mate = other_side(side)
                other_end = None if mate is None else ends[mate]
                segs[side].append(open_segment(side, chapter, other_end, None))
                ends[side] = segs[side][-1][1]
        chapter += 1
        if chapter > limit + 40:
            break
    return segs["writer"], segs["reviewer"], segs["planner"]


def tail_decision(side, at, end, prev_start, book_end):
    """尾段短于下限时由脚本判定并进或新开，不留给调用方手算。"""
    _, _, lo, hi = spec(side)
    label = SIDES[side][0]
    length = end - at + 1
    if book_end is None or end != book_end or length >= lo:
        return None
    if prev_start is None:
        raise SystemExit(f"尾段 {length} 章短于下限 {lo}，并进与否由脚本判定，不手算。"
                         f"加 --prev-start {label}上一段起始章重跑。")
    if prev_start > at - 1:
        raise SystemExit("--prev-start 必须早于 --at")
    merged = book_end - prev_start + 1
    if merged <= hi:
        return (f"并进上一段：{prev_start}-{book_end}（恢复原{label}对话，共 {merged} 章），不新开。\n"
                "恢复失败就暂停并报告，不得新开后当作续用。")
    return (f"必须新开：{at}-{end}（{length} 章，短于下限 {lo}）。"
            f"上一段并完为 {merged} 章，超过上限 {hi}。")


def self_check():
    errors = []
    for n in range(1, 1001):
        writer, reviewer, planner = plan(n)
        errors.extend(f"N={n} {item}" for item in check_plan(n, writer, reviewer, planner))
    writer, reviewer, planner = plan_unknown(200)
    writer_starts = {start for start, _ in writer[1:]}
    reviewer_starts = {start for start, _ in reviewer[1:]}
    shared = writer_starts & reviewer_starts
    if shared:
        errors.append(f"未定章数共同新开 {sorted(shared)[:8]}")
    for name, segs, lo, hi in (("写作", writer, 5, 8), ("审查", reviewer, 3, 5), ("规划", planner, 15, 20)):
        for start, end in segs:
            length = end - start + 1
            if length < lo or length > hi:
                errors.append(f"未定章数 {name} 长度 {length}（{start}-{end}）")
    text = extend_text(33, 40, 36, 40)
    if not text.startswith("延长写作"):
        errors.append("N=40 续写未能错开")
    if "共同换人章：无" not in text:
        errors.append("N=40 续写未给出共同换人章结论")
    if not extend_text(33, 40, 36, 40, 40).startswith("全书已收在第 40 章"):
        errors.append("完本后仍被延长")
    if not render_open("planner", 21, None, None).startswith("规划新开：21-40"):
        errors.append("规划窗口未按默认 20 章开段")
    if not render_open("writer", 1, 0, None).startswith("写作新开：1-8"):
        errors.append("第 1 章对方写 0 被误判为同章结束")
    if not render_open("reviewer", 6, 8, None).startswith("审查新开：6-10"):
        errors.append("审查开段与文档示例不一致")
    if not render_open("writer", 27, 0, 30, 22).startswith("并进上一段：22-30"):
        errors.append("尾段并进判定错误（22-30）")
    if not render_open("writer", 27, 0, 30, 20).startswith("必须新开：27-30"):
        errors.append("尾段超上限判定错误（20-30）")
    if "提示" not in render_open("writer", 25, 20, None):
        errors.append("对方结束章过早未给提示")
    if "提示" not in render_open("writer", 25, 0, None):
        errors.append("对方结束章写 0 未给提示")
    if "已忽略" not in render_open("planner", 21, 8, None):
        errors.append("规划窗口未忽略 --other-end")

    def expect_exit(fn, tag):
        try:
            fn()
        except SystemExit:
            return
        errors.append(f"{tag} 没有报错")

    expect_exit(lambda: render_open("writer", 41, 40, None), "两侧同章结束")
    expect_exit(lambda: render_open("reviewer", 41, 40, None), "两侧同章结束（审查）")
    expect_exit(lambda: render_open("writer", 27, 0, 30), "尾段缺 --prev-start")
    expect_exit(lambda: render_open("writer", 27, 0, 30, 27), "--prev-start 晚于 --at")
    expect_exit(lambda: extend_text(33, 40, 36, 41), "两侧不同章仍被延长")
    if errors:
        print("\n".join(errors[:20]))
        print(f"FAIL {len(errors)}")
        return 1
    print("PASS 1-1000，未定章数 200 章内写作与审查无共同新开，规划窗口独立")
    return 0


def render_plan(n):
    writer, reviewer, planner = plan(n)
    errors = check_plan(n, writer, reviewer, planner)
    if errors:
        raise SystemExit("；".join(errors))
    return "\n".join([
        f"计划章数 N：{n}",
        "写作复用：默认 8，区间 5-10",
        "审查复用：默认 5，区间 3-7",
        "规划复用：默认 20，区间 15-30",
        f"写作区间：{fmt_range(writer)}",
        f"审查区间：{fmt_range(reviewer)}",
        f"规划区间：{fmt_range(planner)}",
        "写作与审查中途共同换人章：无",
        "规划窗口独立，不与写作／审查错开",
    ])


def render_open(side, at, other_end, book_end, prev_start=None):
    label, _, lo, hi = spec(side)
    hints = []
    if side == "planner":
        if other_end is not None:
            hints.append("提示：规划窗口不参与写作／审查错开，--other-end 已忽略。")
    else:
        if other_end and other_end == at - 1:
            if book_end is not None and book_end == at - 1:
                return f"全书已收在第 {book_end} 章，两侧同时结束，不再新开。"
            raise SystemExit(f"两侧都停在第 {at - 1} 章，不能在同一章同时换新上下文。"
                             f"改用 --extend --writer-start 写作段起 --writer-end {at - 1} "
                             f"--reviewer-start 审查段起 --reviewer-end {at - 1}。")
        if at > 1 and not other_end:
            hints.append("提示：--other-end 写 0 只用于对方还没有结束章；对方已有当前段时写它的结束章，"
                         "否则可能与对方撞在同一章换人。")
        elif other_end and other_end < at - 1:
            hints.append(f"提示：对方结束章 {other_end} 早于本段前一章 {at - 1}，"
                         "请确认这是对方当前段结束章。")
    start, end = open_segment(side, at, other_end, book_end)
    decision = tail_decision(side, start, end, prev_start, book_end)
    lines = [decision] if decision else [f"{label}新开：{start}-{end}"]
    return "\n".join(lines + hints)


def extend_text(writer_start, writer_end, reviewer_start, reviewer_end, book_end=None):
    if writer_end != reviewer_end:
        raise SystemExit("两侧没有停在同一章，用 --open 开下一段")
    if book_end is not None and writer_end >= book_end:
        return f"全书已收在第 {book_end} 章，两侧同时结束，不再续写。"
    writer_len = writer_end - writer_start + 1
    reviewer_len = reviewer_end - reviewer_start + 1
    if writer_len + 1 <= 10:
        start, end = open_segment("reviewer", writer_end + 1, writer_end + 1, None)
        writer_switch, reviewer_switch = writer_end + 1, end
        lines = [f"延长写作：{writer_start}-{writer_end + 1}（恢复原写作对话）",
                 f"审查新开：{start}-{end}"]
    elif reviewer_len + 1 <= 7:
        start, end = open_segment("writer", reviewer_end + 1, reviewer_end + 1, None)
        writer_switch, reviewer_switch = end, reviewer_end + 1
        lines = [f"延长审查：{reviewer_start}-{reviewer_end + 1}（恢复原审查对话）",
                 f"写作新开：{start}-{end}"]
    else:
        return "暂停。两侧都已到长度上限。请用户指定哪一侧改为新上下文，不得两边都当成续用。"
    shared = {writer_switch} & {reviewer_switch}
    lines.append(f"写作换人章：{writer_switch}；审查换人章：{reviewer_switch}；"
                 f"共同换人章：{'无' if not shared else sorted(shared)}")
    return "\n".join(lines)


def main(argv):
    parser = argparse.ArgumentParser(description="计算子代理窗口")
    parser.add_argument("--n", type=int)
    parser.add_argument("--open", choices=ORDER)
    parser.add_argument("--at", type=int)
    parser.add_argument("--other-end", type=int)
    parser.add_argument("--end", type=int)
    parser.add_argument("--prev-start", type=int)
    parser.add_argument("--extend", action="store_true")
    parser.add_argument("--writer-start", type=int)
    parser.add_argument("--writer-end", type=int)
    parser.add_argument("--reviewer-start", type=int)
    parser.add_argument("--reviewer-end", type=int)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    if args.check:
        return self_check()
    if args.n is not None:
        if args.n < 1:
            raise SystemExit("章数至少为 1")
        print(render_plan(args.n))
        return 0
    if args.open:
        if args.at is None:
            raise SystemExit("--open 需要 --at")
        if args.open != "planner" and args.other_end is None:
            raise SystemExit("--open writer／reviewer 需要 --at 和 --other-end")
        print(render_open(args.open, args.at, args.other_end, args.end, args.prev_start))
        return 0
    if args.extend:
        needed = (args.writer_start, args.writer_end, args.reviewer_start, args.reviewer_end)
        if any(v is None for v in needed):
            raise SystemExit("--extend 需要两侧起止章")
        print(extend_text(*needed, book_end=args.end))
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
