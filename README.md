# amputee-character-writing · 截肢者角色创作技能库

为含截肢或先天肢体缺如角色的虚构作品提供物理一致性核查，支持创作、续写、改写与审校。现实题材和非现实设定均可使用。

**当前版本** [v4.2.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.2.0) · [技能入口](./amputee-character-writing/SKILL.md) · [安装与部署](#快速安装与部署) · [版本记录](#分支策略与版本记录)

## v4.2.0 更新说明

本版对全部 32 份技能文件做了一轮细化打磨，重点补齐了现实生活、战斗和穿戴场景里最容易被 AI 写错的物理细节，也让跨段续写和纯审校更严谨。文件数量、安装路径和调用方式均保持不变。

- **续写不“失忆”，审校不“偷改前提”**　同一故事换场、换视角或再次交手时，会持续记住已经确认的缺肢、脱具和恢复状态，不会因为后来遮住了就当没发生。纯审校在对比改句时，不会悄悄改掉原本的结构和接触条件来圆结果。
- **战斗与接触更讲究逻辑**　每次出手和有意接触之前，先核对当事人当下以为能碰到什么，再沿着轨迹核对实际碰到了什么。不会凭空让对手去打已知不存在的肢体或空处，也不会因为缺肢就自动安排落空或反击。同时补上假肢远端受击时的杠杆力矩传导细节（管架没断也可能引起压挫、扭伤或悬吊错位）。
- **日常环境物理更写实**　新增和细化了急刹转弯时的轮椅滑移与倾覆、碎石/沙地/地毯等不同地面的打滑和滚阻、假肢涉水浮沉（有密闭空腔或发泡外罩时不一定沉底）、极温热传导与低温对液压假膝及电池的影响、碳纤维/金属件导电与静电，以及热成像与强磁场/金属探测的表现。
- **假肢与穿戴细节更准确**　补充了经皮骨整合（骨锚定）假肢、几何对线稳定膝、承重制动膝、四连杆膝、无足跟 J 形跑刀的特点，以及硬质假手/双指钩单点夹持偏心物件易翻转滑移、大负荷发力时肌电信号串扰误触发、接受腔口缘限制极限活动范围等现象。
- **衣物与开尾拉链**　写清了开尾拉链两侧分离时插管就位啮合的过程、固定踝假脚穿窄口高帮靴容易卡踝、肩外侧缺少隆起时包带容易滑落，以及紧身弹力面料在微汗皮肤或硅胶表面拉紧后摩擦力增大的情况。
- **类型表述更严谨一致**　逐份梳理了全部 15 个类型文件和 9 个器具文件，统一了自然手足/真实关节与假肢构件的区分，避免把单侧缺失描述套死在双上肢或对侧必然完好的假设上；同时补细了部分表外平面（如肩胛带切除、肘离断、腕离断、赛姆截肢等）的覆写条件。

## 核心定位与原则

本技能只处理与肢体缺失相关的解剖、生理、受力、穿脱、器具和世界设定。采用纯 Markdown，不依赖第三方库。结构与镜像校验使用 Python 标准库。

1. **按实际条件判断**　身体结构允许、本人会操作、当下成功分别判断。接触、穿戴、持有、承重与控制可能同时发生，只有要求互斥时才构成冲突。
2. **保留信息差**　人物能看到或感知的内容可能有限。省略中间步骤、猜测、误判、隐瞒或转述本身不构成物理矛盾。
3. **尊重世界设定**　显式设定只改写声明范围，兼容硬规则、软规则、无代价能力和完全恢复。未改写处沿用物理基线。
4. **保持创作自由**　文风、视角、人物关系、行动选择、尺度与结局依照委托。核查留在幕后，术语可按语境转译，正文无需讲解力学过程。

## 仓库目录结构（32 个技能文件）

```text
.
├── README.md                                        # 仓库说明、安装指引与版本记录
├── AGENTS.md                                        # 仓库与工作区维护规范及验收流程
├── .gitattributes
├── .gitignore
└── amputee-character-writing/                       # 技能主目录（共 32 个 Markdown 文件）
    ├── SKILL.md                                     # 主入口（定位与零干预、事实基线、设定自洽、映射与幕后核查，142 行）
    └── references/
        ├── hip-disarticulation-single.md            # 单侧髋离断（髋关节离断）
        ├── hip-disarticulation-bilateral.md         # 双侧髋离断（髋关节离断）
        ├── transfemoral-single.md                   # 单侧大腿截肢（膝上截肢）
        ├── transfemoral-bilateral.md                # 双侧大腿截肢（膝上截肢）
        ├── transtibial-single.md                    # 单侧小腿截肢（膝下截肢，已登记可选）
        ├── transtibial-bilateral.md                 # 双侧小腿截肢（膝下截肢，已登记可选）
        ├── shoulder-disarticulation-single.md       # 单侧肩离断（肩关节离断）
        ├── shoulder-disarticulation-bilateral.md    # 双侧肩离断（肩关节离断）
        ├── transhumeral-single.md                   # 单侧上臂截肢（肘上截肢）
        ├── transhumeral-bilateral.md                # 双侧上臂截肢（肘上截肢）
        ├── transradial-single.md                    # 单侧前臂截肢（肘下截肢，已登记可选）
        ├── transradial-bilateral.md                 # 双侧前臂截肢（肘下截肢，已登记可选）
        ├── single-upper-single-lower.md             # 单上下肢截肢（一侧上肢加一侧下肢，同侧/异侧）
        ├── triple-limb.md                           # 三肢截肢（A 类单手 / B 类单腿）
        ├── quadruple-limb.md                        # 四肢截肢（含高低平面混合规则）
        ├── extended-planes.md                       # 表外延伸截肢平面代理与差异指南（8 类）
        ├── device-loss.md                           # 失去辅具时的结构替代矩阵
        ├── clothing.md                              # 服装几何拓扑与辅具耦合
        ├── daily-environments.md                    # 常见环境、日常操作、起居及多人协作
        ├── adult-writing.md                         # 情欲与亲密场景物理、生理与状态连续性
        ├── genre-adaptation.md                      # 多题材接口、多种族部位与设定自洽约束
        ├── combat.md                                # 战斗目标、轨迹、接触与逐类型力学
        └── devices/                                 # 9 类器具文件（各含 4 要素）
            ├── elbow-crutches.md                    # 肘拐（前臂拐）
            ├── axillary-crutches.md                 # 腋拐
            ├── upper-limb-prostheses.md             # 上肢假肢
            ├── lower-limb-prostheses.md             # 下肢假肢
            ├── manual-wheelchairs.md                # 手动轮椅
            ├── power-wheelchairs.md                 # 电动轮椅
            ├── canes-and-walkers.md                 # 手杖与助行器（各含一套 4 要素）
            ├── transfer-boards.md                   # 转移板
            └── residual-limb-socks-and-liners.md    # 残肢袜套、内衬与接受腔界面耗材
```

- **15 个类型文件**统一采用 4 栏结构：`解剖与形态事实`、`功能、力学与控制边界`、`常见物理穿帮`（仅做证伪）、`组合叠加规则`。当前共 **318 条**事实条目（单文件 19–26 条）与 **172 组**证伪条目（单文件 10–14 组）。
- **9 个器具文件**统一采用 4 要素结构：`结构与机械原理`、`类型适配条件`、`穿脱、上下与状态切换`、`能力边界与物理失效因果`（`canes-and-walkers.md` 含手杖与助行器两套）。

---

## 快速安装与部署

### 1. 获取指定版本

```bash
git clone --branch amputee-character-writing-v4.2.0 --single-branch https://github.com/suhuicongzhi123/skills---.git
cd skills---
```

需要跟踪主线时，将上面的标签换成 `main`。

### 2. 选择一个安装位置

将仓库内的 `amputee-character-writing/` 目录复制到下列位置之一。若已有本地修改，先比较差异，避免覆盖。

| 范围 | 部署后的入口 |
|---|---|
| 当前用户 | `~/.agents/skills/amputee-character-writing/SKILL.md` |
| 单个项目 | `<项目根目录>/.agents/skills/amputee-character-writing/SKILL.md` |

在仓库根目录执行下列命令，可将入口和引用文件安装到当前用户目录。同名文件会被覆盖。若从早期版本升级，核对下方校验结果后再处理遗留文件。

**Windows PowerShell**

```powershell
$target = Join-Path $env:USERPROFILE ".agents/skills/amputee-character-writing"
foreach ($part in @(".", "references", "references/devices")) {
    $source = Join-Path "./amputee-character-writing" $part
    $dest = Join-Path $target $part
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Get-ChildItem -LiteralPath $source -File -Filter "*.md" | Copy-Item -Destination $dest -Force
}
```

**macOS / Linux**

```bash
target="$HOME/.agents/skills/amputee-character-writing"
mkdir -p "$target/references/devices"
cp amputee-character-writing/SKILL.md "$target/"
cp amputee-character-writing/references/*.md "$target/references/"
cp amputee-character-writing/references/devices/*.md "$target/references/devices/"
```

### 3. 使用与按需加载

从 [SKILL.md](./amputee-character-writing/SKILL.md) 开始，按人物与动作选取相关段落。复合缺失先读复合类型，再按各侧实际平面取基础文件。表外平面按实际结构覆写。

- [日常环境](./amputee-character-writing/references/daily-environments.md) 第 6 节处理取放、清洁、触屏和饮食，第 7 节处理门、家具、转移与卧位。
- [服装](./amputee-character-writing/references/clothing.md) 处理穿脱、衣物受力、拉链和衣袋。[战斗](./amputee-character-writing/references/combat.md) 处理目标、轨迹、接触和攻防中的部位占用。
- 仅作背景的器具只延续位置。临时换手或卸力不自动触发失具，计划性脱具且无替代需求时跳过失具文件。
- 初稿只取相关正向事实，复核已有文字时再查适用的反例。引用文件中提到的物件不会触发连锁加载。

## 分支策略与版本记录

### 分支说明

| 分支 | 定位 | 当前对齐版本 |
|---|---|---|
| `main` | 稳定主线发布分支 | `amputee-character-writing-v4.2.0` |
| `preview` | 预发布验证分支 | `amputee-character-writing-v4.2.0` |
| `develop` | 日常开发与集成主线 | `amputee-character-writing-v4.2.0` |

### 版本演进（`amputee-character-writing`）

- **[`amputee-character-writing-v4.2.0`](#v420-更新说明)**（全库 32 文件细化、环境与器具力学补强、状态连续性收紧）
  - 保留 32 份技能文件及原有安装路径。入口为 142 行。15 份类型文件共 318 条事实、172 组证伪。
  - [查看与 v4.1.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.1.0...amputee-character-writing-v4.2.0)

- **`amputee-character-writing-v4.1.0`**（成稿纠错、肩髋离断、战斗与日常操作）
  - 保留 32 份技能文件及原有安装路径。入口为 138 行。15 份类型文件共 318 条事实、172 组证伪。
  - [查看与 v4.0.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.0.0...amputee-character-writing-v4.1.0)

- **`amputee-character-writing-v4.0.0`**（L1 物理事实核纯化重构 · 32 文件版）
  - **架构纯化与移除示范样例（34 → 32 文件）**：彻底移除 `examples/` 目录（`realistic-scene.md`、`fantasy-scene.md`），将技能库收敛为纯粹的 **L1 物理事实核**（1 入口 + 15 类型 + 9 器具 + 7 通用与专题），删除通用写作课、心理/审美预设、L2/L3 安全与保养祈使条款及注释消融补丁。
  - **重写类型 4 栏与器具 4 要素结构**：15 个类型文件收敛为 4 栏（共 307 条事实、165 组仅证伪的 `错误写法 → 物理事实`）；9 个器具文件收敛为 4 要素（`canes-and-walkers.md` 含两套）；`SKILL.md` 精简为 95 行。
  - **标准解剖术语与称谓对称原则**：全库正文统一采用标准、中性的解剖学部位词、力学术语与设备标准编号精确标定结构，仅在 `SKILL.md` 与 `references/genre-adaptation.md` 保留按题材、视角与文风自然选用或转译的对称原则。
  - **边界细化与跨文件一致性修正**：明确“物理事实与人物所知”分离及设定自洽约束（兼容硬规则、软规则与无代价/完全恢复）；修正跨文件事实冲突（单侧下肢戴具/未戴具单腿跳与逐件器具切换、肩胛带与衣料被动牵动、机械肘与跨肘悬吊、部分足推进、手杖与髋关节减荷、踏板行程与可达性、电动轮椅电磁制动与双电机离合释放杆独立状态、内衬与补容积袜层次及鞋跟差等）。
  - **同步更新维护规范与三分支发布**：同步更新 `AGENTS.md` 与 `README.md`，完成 `main` / `preview` / `develop` 三分支同步推送与打标。

- **`amputee-character-writing-v3.1.0`**（全库消除额外限制因素 · 34 文件版）
  - **全面消除额外限制与安全守则（P0 + P1 + P2）**：针对全库 32 个业务文件完成统一治理，仅保留 L1 解剖存在性、并发占用、衣物/器械几何拓扑、硬件联锁与显式超常规则；彻底清除对单腿跳、跪移、爬行、故障、疲劳、湿滑、坡道、驾驶、轮椅锁止及残端触碰等物理可行动作附加的距离、地形、安全、体能与停用限制，`device-loss.md` 替代矩阵收敛为纯结构二元判定（可用／不可用）。
  - **对比实测验证解除隐性轮椅锚定**：基于 DeepSeek 同题（“左腿髋离断女主小说”）4 次采样对比测试——中立物理代价版 4/4 次仍因风险厌恶偏置全部选择轮椅；本版（完全消除限制因素版）4 次测试释放为 3 次假肢、1 次拐杖，且未发现实质性物理穿帮。
  - **同步更新规范文档与三分支发布**：同步更新 `README.md` 与 `AGENTS.md` 跨文件一致性基准，完成 `main` / `preview` / `develop` 三分支同步推送与打标。

- **`amputee-character-writing-v3.0.0`**（正式接管主线 · 34 文件版）
  - **正式替代旧库**：彻底移除旧库 `novel-amputee-writing` 及旧归档文件，由 `amputee-character-writing` 全面接管仓库并完成 `main` / `preview` / `develop` 三分支同步发布；同步更新 `README.md` 与 `AGENTS.md`。
  - **新增成人向与亲密性描写专题**：新增 `references/adult-writing.md`，界定与 `daily-environments.md` 的触发边界，建立五项场景状态台账、穿戴/脱卸/无具三态连续性管理、全大类与表外平面体位力学矩阵、单纯截肢生理基线及反道德合规脚本/反健全人滤镜红线。
  - **全库升级残肢形态四轴与自主控制五源归因**：15 个类型文件与 `extended-planes.md` 同步补齐结构止点、表面成因可变项、静息/发力动态与视角距离阈值，严分主动控制、非自主抽缩、幻肢主观感、被动位移与器具机械动作，清除正文高频说明文标签腔。
  - **去轮椅默认锚定与反照抄强化**：全库有完整健腿类型去除轮椅默认日常举例，进一步强化底层因果复用与反示例照搬约束。
- **`amputee-character-writing-v2.3.0`**（33 文件版）
  - 全库骨骼与关节解剖术语统一替换为日常身体部位表述，新增题材语境化动态选词规则。
- **`amputee-character-writing-v2.2.0`**（33 文件版）
  - 消除跨文件口径冲突，统一长裤穿脱、分层驾驶、混合悬吊与电动轮椅充电联锁规范，新增 `references/extended-planes.md`（8 类表外延伸截肢平面代理与覆写指南）。
- **`amputee-character-writing-v2.1.0`**（32 文件版）
  - 首次合入仓库开发线，构建 15 个高低平面类型、9 类辅具专题、穿搭/失具/日常环境/题材适配/战斗核心模块与双题材样例。

---

## 本地结构与镜像校验

完整维护规则与跨文件一致性检查详见 [AGENTS.md](./AGENTS.md)。在仓库根目录可直接执行：

```bash
# 1. 基础结构、编码（UTF-8 无 BOM / LF）与文件数量校验（32 个 Markdown、无 examples/、SKILL.md <= 200 行、9 个器具文件）
python -c "from pathlib import Path; r=Path('amputee-character-writing'); f=list(r.rglob('*.md')); assert len(f)==32, len(f); assert not (r/'examples').exists(); assert len((r/'SKILL.md').read_text(encoding='utf-8').splitlines())<=200; assert len(list((r/'references/devices').glob('*.md')))==9; assert all(not p.read_bytes().startswith(b'\xef\xbb\xbf') and b'\r\n' not in p.read_bytes() for p in f); print('BASIC_STRUCTURE_OK',len(f))"

# 2. 与用户级部署副本的 SHA-256 哈希一致性校验
python -c "from pathlib import Path; import hashlib; a=Path('amputee-character-writing'); b=Path.home()/'.agents/skills/amputee-character-writing'; h=lambda r:{p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in r.rglob('*.md')}; x=h(a); y=h(b); assert x==y, {'only_repo':sorted(set(x)-set(y)),'only_user':sorted(set(y)-set(x)),'different':sorted(k for k in set(x)&set(y) if x[k]!=y[k])}; assert not (b/'examples').exists(); print('MIRROR_MATCH',len(x))"
```
