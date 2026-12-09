#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""小说正文确定性检查脚本（v30.1.0）。

定位：
  高信噪比、零外部依赖的审校辅助扫描器，用于快速抓取元语言照搬、
  正文科普、无拐空窗误用双腿动词、轮椅边界及题材/类型硬穿帮。
  所有命中均为“候选线索”，最终由审校人员结合语境裁定。

用法：
  单章检查：
    python 审查层/确定性检查.py 章节.md [--no-wheelchair] [--hip] [--ak] [--shoulder] [--ancient] [--a-grade]
  跨章重复统计：
    python 审查层/确定性检查.py --cross 目录或文件1 [文件2 ...]

退出码：
  0 = 无 HIGH 级候选命中
  2 = 存在 HIGH 级候选命中（需人工核实/返修）
  1 = 参数或文件读取错误
"""
import argparse
import io
import re
import sys
from collections import Counter
from pathlib import Path


# 通用单章规则：(编号, 级别, 说明, 编译后正则, 所需开关或 None)
RULES = [
    (
        "C01",
        "HIGH",
        "元语言「腾手」照搬（正文改用伸手、抬手、并拐推门等自然动词）",
        re.compile(r"腾出?(?:一?只|另?一只|左|右)?手|腾手"),
        None,
    ),
    (
        "C02",
        "HIGH",
        "行动蓝图套话照搬（按人物语气重写为鲜活中文）",
        re.compile(
            r"一下一下跳(?:过去|回|到|着|了)|"
            r"脚掌(?:和|与)脚后?跟交替挪|"
            r"撑起与落下的一下|"
            r"人被送起来再落下|"
            r"手推一轮|肩背吃上|"
            r"蹬地[、，]腾空[、，]落地"
        ),
        None,
    ),
    (
        "C03",
        "HIGH",
        "幕后技能库/流程黑话泄漏正文",
        re.compile(
            r"工程核对|正文露出|感官卡|窗口指纹|三维硬隔离|"
            r"受限看点|情绪收益|叙事基准|虚构豁免|代偿事件|因果四拍|"
            r"读者即观看者|高点留白|双任务并发|时间抢拍|空间挤压|"
            r"错位边界校准|关系呼吸轨|博弈对抗轨|有尊严的脆弱|一实一空并置|精准松绑|反自我阉割"
        ),
        None,
    ),
    (
        "C04",
        "HIGH",
        "正文科普、熟练度背书、选择理由说明书或合规声明",
        re.compile(
            r"臂丛神经|承重原理|代偿机制|熟练度背书|"
            r"按规定.{0,8}轮椅|非医学专业|未经医学核实|"
            r"权衡了?.{0,10}(?:时间成本|拿拐|成本).{0,8}(?:决定|选择)"
        ),
        None,
    ),
    (
        "C05",
        "HIGH",
        "轮椅边界预警（已开启 --no-wheelchair，核实是否误给完整健腿角色配用）",
        re.compile(r"轮椅"),
        "no_wheelchair",
    ),
    (
        "C06",
        "HIGH",
        "无拐/卸具空窗期疑似误用双腿交替动词（核实动作发出者是否为单腿主角）",
        re.compile(
            r"(?:(?:(?:把|将)?双?拐(?:杖)?(?:靠|放|搁|立|扔|丢|落)|没拿拐|未拿拐|没拄拐|"
            r"卸(?:下|掉|了)假肢|没穿假肢|光着?脚|赤着?脚|去(?:门边|墙边|玄关)?(?:拿|取)拐)"
            r"[^。！？\n]{0,24}"
            r"(?:走过去|走回|走到|走进|走出|走来|走了过去|走了两步|迈步|迈出脚步|大步走|快步走|踱步))|"
            r"(?:(?<![拄撑架]着拐)(?<![拄撑架]拐)"
            r"(?:走(?:过去|回|到|向|去|近)|走了过去|迈步(?:去|向|到|走)?|大步走(?:到|去|向)?|快步走(?:到|去|向)?|踱步(?:到|去)?)"
            r"[^。！？，；\n]{0,18}"
            r"(?:(?:拿|取|抓|抄|捡|拎)起?(?:那副|两支|双|单)?拐|(?:把|将)(?:双|单)?拐(?:杖)?(?:拿|取|抓|抄|捡)起|"
            r"(?:穿|套|装|戴)上?(?:好|回)?假肢|(?:把|将)假肢(?:穿|套|装|戴)上))"
        ),
        None,
    ),
    (
        "C07",
        "MEDIUM",
        "拐杖动作力学候选（核实是否起身前夹腋、悬空勾重/易洒物或装酷叩台面点人）",
        re.compile(
            r"(?:先.{0,6}夹(?:紧|稳|好).{0,6}腋.{0,10}(?:站起|起身|撑起|蹬直))|"
            r"(?:用?拐.{0,8}(?:勾|钩|挑).{0,8}(?:杯把|热杯|水杯|汤碗|包带|瓶口|抽屉环))|"
            r"(?:用?拐.{0,6}(?:叩|敲击?).{0,6}(?:台面|桌面)|用?拐.{0,6}打拍子|用?拐.{0,6}(?:点|指)着.{0,4}(?:他|她|人|胸口|鼻子))"
        ),
        None,
    ),
    (
        "C08",
        "HIGH",
        "髋离断解剖边界预警（已开启 --hip，核实是否误写患侧股骨动作/吊袜带/坐骨悬空）",
        re.compile(
            r"(?:(?:患侧|残侧|空侧|缺失侧).{0,10}(?:抬腿|夹住|顶起裤管|吊袜带))|"
            r"(?:坐骨.{0,8}悬空|一晚上悬着)"
        ),
        "hip",
    ),
    (
        "C09",
        "HIGH",
        "肩离断解剖边界预警（已开启 --shoulder，核实是否误写空肩侧夹物或肘弯挂包）",
        re.compile(
            r"(?:(?:患侧|残侧|空肩|断臂|残臂).{0,8}(?:夹住|肘弯|抵住门|夹着(?:书|包|文件)))"
        ),
        "shoulder",
    ),
    (
        "C10",
        "MEDIUM",
        "「残端/软肉一绷一松」机械打卡候选（无直接触碰/磕碰/卸具温差时删去）",
        re.compile(
            r"(?:软肉|残端|残肢|腰胯那侧).{0,10}(?:一绷|绷紧|绷住).{0,12}(?:松开|放松|松下来)"
        ),
        None,
    ),
    (
        "C11",
        "INFO",
        "高频 AI 翻译腔或套话候选（可顺手改为具体感官与动作）",
        re.compile(
            r"难以言喻的复杂|不易察觉的|空气仿佛凝固|温润的?包浆|岁月可亲"
        ),
        None,
    ),
    (
        "C12",
        "HIGH",
        "古装时代词穿帮（已开启 --ancient，替换为时代本色词）",
        re.compile(
            r"硅胶|碳纤维?|魔术贴|铝合金|钛合金|微处理器|接受腔|无障碍(?:通道|坡道|卫生间)|"
            r"幻肢|神经瘤|残肢袜|拉链|松紧带|水泥(?:地|路)?|瓷砖|沙发|塑料|不锈钢|尼龙"
        ),
        "ancient",
    ),
    (
        "C13",
        "HIGH",
        "A 档全年龄尺度预警（已开启 --a-grade，核实是否越界）",
        re.compile(r"阴蒂|阴道|龟头|阴茎|射精|高潮喷|抽插|肉棒|花穴"),
        "a_grade",
    ),
    (
        "C14",
        "HIGH",
        "中长膝上（经股）边界预警（已开启 --ak，核实是否误写长裤硬塞裤腰或裸残端垂直跪撑）",
        re.compile(
            r"(?:裤管.{0,10}塞进?裤腰|塞进?裤腰.{0,10}裤管)|"
            r"(?:(?:大腿)?残(?:端|肢).{0,8}跪在(?:床|地|垫|沙发))"
        ),
        "ak",
    ),
]


def scan_file(path: Path, flags: dict) -> list:
    """扫描单个文件，返回命中列表 [(rule_id, level, line_no, snippet, desc)]。"""
    text = io.open(path, encoding="utf-8").read()
    lines = text.splitlines()
    hits = []
    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            continue
        for rule_id, level, desc, pattern, req_flag in RULES:
            if req_flag and not flags.get(req_flag, False):
                continue
            for m in pattern.finditer(line):
                start = max(0, m.start() - 12)
                end = min(len(line), m.end() + 12)
                snippet = line[start:end].strip()
                hits.append((rule_id, level, line_no, snippet, desc))
    return hits


def run_cross(targets: list) -> int:
    """跨章重复短语与高频句式扫描，帮助识别多章连写产生的口头禅。"""
    files = []
    for t in targets:
        p = Path(t)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.md")))
            files.extend(sorted(p.rglob("*.txt")))
        elif p.is_file():
            files.append(p)
        else:
            print(f"错误：路径不存在 -> {t}", file=sys.stderr)
            return 1
    if len(files) < 2:
        print("跨章统计至少需要 2 个章节文件。", file=sys.stderr)
        return 1

    clean_re = re.compile(r"[^\u4e00-\u9fff]")
    doc_freq = Counter()
    total_freq = Counter()
    win = 8

    for f in files:
        text = io.open(f, encoding="utf-8").read()
        zh = clean_re.sub("", text)
        seen_in_doc = set()
        for i in range(max(0, len(zh) - win + 1)):
            gram = zh[i : i + win]
            total_freq[gram] += 1
            seen_in_doc.add(gram)
        for gram in seen_in_doc:
            doc_freq[gram] += 1

    print(f"== 跨章口头禅与复读扫描（共 {len(files)} 章，窗口 {win} 汉字）==")
    shown = []
    for gram, df in doc_freq.most_common(200):
        if df < max(2, len(files) // 2):
            break
        if any(gram in prev or prev in gram for prev in shown):
            continue
        shown.append(gram)
        print(f"  「{gram}」 覆盖 {df}/{len(files)} 章，共 {total_freq[gram]} 次")
        if len(shown) >= 20:
            break
    if not shown:
        print("  未发现高频跨章机械复读片段。")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="截肢题材小说确定性审校扫描器（v30.1.0）")
    parser.add_argument("targets", nargs="+", help="待检查章节路径（--cross 模式可传目录或多文件）")
    parser.add_argument("--cross", action="store_true", help="跨章高频复读与口头禅扫描模式")
    parser.add_argument("--no-wheelchair", action="store_true", help="角色保留完整健腿禁配轮椅")
    parser.add_argument("--hip", action="store_true", help="开启单侧髋离断解剖边界检查")
    parser.add_argument("--ak", action="store_true", help="开启单侧中长膝上（经股）着装与承重边界检查")
    parser.add_argument("--shoulder", action="store_true", help="开启单侧肩离断解剖边界检查")
    parser.add_argument("--ancient", action="store_true", help="开启古装现代词穿帮检查")
    parser.add_argument("--a-grade", action="store_true", help="开启 A 档全年龄尺度检查")
    args = parser.parse_args()

    if args.cross:
        return run_cross(args.targets)

    flags = {
        "no_wheelchair": args.no_wheelchair,
        "hip": args.hip,
        "ak": args.ak,
        "shoulder": args.shoulder,
        "ancient": args.ancient,
        "a_grade": args.a_grade,
    }

    high_count = 0
    med_count = 0
    info_count = 0

    for target in args.targets:
        path = Path(target)
        if not path.is_file():
            print(f"错误：文件不存在 -> {target}", file=sys.stderr)
            return 1
        try:
            hits = scan_file(path, flags)
        except UnicodeError as exc:
            print(f"错误：文件非 UTF-8 编码 -> {target} ({exc})", file=sys.stderr)
            return 1

        print(f"== 确定性检查：{path.as_posix()} ==")
        if not hits:
            print("  无候选命中。")
            continue
        for rule_id, level, line_no, snippet, desc in hits:
            if level == "HIGH":
                high_count += 1
            elif level == "MEDIUM":
                med_count += 1
            else:
                info_count += 1
            print(f"  [{level:<6}] {rule_id} L{line_no}: 「{snippet}」 -> {desc}")

    print(f"---- 汇总：HIGH={high_count} | MEDIUM={med_count} | INFO={info_count}")
    if high_count > 0:
        print("结论：发现 HIGH 级候选命中，请人工逐条核实并做靶向精修。")
        return 2
    print("结论：PASS（0 HIGH 级命中）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
