# 截肢者角色创作与去 AI 化技能库（amputee-character-writing & amputee-prose-deai）

本仓库收录并同步发布两套可独立使用、亦可协同配合的中文虚构创作技能：

- **[`amputee-character-writing`](./amputee-character-writing/SKILL.md)**（32 个文件，v4.3.0）：**L1 物理事实核**，核对含截肢或先天肢体缺如角色的身体、动作、辅具、穿戴和世界设定的物理一致性，支持创作、续写、改写与审校。
- **[`amputee-prose-deai`](./amputee-prose-deai/SKILL.md)**（7 个文件，2026-12-23 双技能联动优化版）：**表达层去 AI 化与文风校准**，消除通用及截肢题材特有的 AI 写作惯性，支持直写/续写、带事实锁润色、局部单句顺句与纯诊断。

拉取本仓库主线分支即可**一次性获取全部两个技能**（共 **39 个 Markdown 文件**）。现实题材和非现实设定均可使用。

**当前同步** [主线 `main`](https://github.com/suhuicongzhi123/skills---/tree/main) · [物理技能入口](./amputee-character-writing/SKILL.md) · [去 AI 化技能入口](./amputee-prose-deai/SKILL.md) · [安装与部署](#快速安装与部署) · [版本记录](#分支策略与版本记录)

## 最新更新说明

本次同步新增独立技能 **`amputee-prose-deai`**（共 7 个 Markdown 文件，清单 SHA-256 `e953293a817cfca250da39f1f73a49c3d521f399610bf58a9d3c9e9cb79d6bb7`），并保留现行 **`amputee-character-writing` v4.3.0**（共 32 个 Markdown 文件，清单 SHA-256 `b9bb28c6064bd8e917c73c8e476e118fcbd8a1ad4748494a2796f132a914caa`）。用户拉取 `main` / `preview` / `develop` 任一分支均可直接获得全部两个技能。

### 新增独立技能：`amputee-prose-deai`（2026-12-23 双技能联动优化版）

- **职责分离与冲突裁决**：专管表达层（结构、节奏、视角、对白、词法、感官与情绪自然度），不介入 L1 物理裁定、不预设单一文风；固定裁决优先级为 `锁定事实与物理清晰度 > 委托原话与有意安排 > 前文文风指纹与目标题材风格 > 去 AI 化规则`。
- **四种工作模式与强保真禁区**：支持直写/续写、带事实锁润色、局部单句顺句（仅改目标 1–2 句）与纯诊断（不改正文）。纯物理审校、变体比较、只改物理错处、只改标点或时态、禁止扩写或逐字保真等任务不执行表达润色；遇实质物理穿帮或事实锁冲突时停止润色并交回 `amputee-character-writing` 或委托人。
- **双维去 AI 化与反误杀边界**：覆盖 6 类截肢题材专属 AI 惯性（无端励志与苦难奇观、打卡式提及、力学说明书腔、代偿流水账、配角客服关怀腔、材质/残肢感官套话）与 6 类通用虚构 AI 惯性（结构均质、段尾升华、情绪贴签、视角渗漏与发言腔对白、低熵重复与翻译腔、情绪磨圆与隐性说教），并配套六维文风指纹抽取、免杀白名单与六大题材分界表，防止洗成统一的极简冷硬短句。
- **双技能联动优化**：补齐事实锁“本段显性锚点 vs 幕后约束”分层、局部单句顺句消化医学档案前缀两分规则、模糊日常略写防歧义转译与实质穿帮熔断区分、双技能并载与承接物理初稿时防底本词库回渗、新角色首秀必要清晰度锚点反误杀（严守遮挡禁透视边界），并按需收窄参考文件加载范围。

### `amputee-character-writing` v4.3.0 更新说明

本版更新了 24 份技能文件（+63 / -54 行），重点收紧了委托排除项与开放创作边界、幕后核查隔离、泛称拐杖与独立单腿跳判定，以及假肢随动铰链、骨整合无口缘限位和电动轮椅离合/抱闸状态等物理细节。文件数量（32 份）、安装路径和调用方式均保持不变。

- **委托排除范围与开放创作边界**　在 `SKILL.md` 明确区分“开放创作未交代装备”与“显式排除某类器具”，排除已明示的器具类别不连带排除其他未提及器具（如排除假肢、轮椅均不排除拐杖）或完整腿独立单腿跳等身体动作；不得从排除项推定其余方式的优先级、频率或切换顺序，也不得因排除辅具就把普通物件强行代用。
- **幕后核查隔离与交付前复读**　强化核查与限制留在幕后的要求，不借旁白、对白或心声清点未用器具、证明动作可行或转述核查分类；在执行流程新增第 5、6 步复读，检查排除项有无遗漏或扩大、有无多余限制复述，以及句数、形式、指代、原话和改写范围外事实是否完整保留。
- **纯审校、变体比较与获准改写更严密**　明确物理可行但违反显式排除项仍属冲突；变体比较须分别核对原句与改句（漏报原句矛盾亦属漏审）；获准改写仅改时态、标点或措辞时必须保留原句明写的身体与穿戴事实。
- **泛称拐杖与单腿跳表述统一**　泛称拐杖可沿用泛称，单拐、双拐仅表示数量，拐型未明时不默认手杖、腋拐或肘拐；单侧髋离断、大腿截肢、小腿截肢文件同步补明“单拐或双拐可与完整腿配合移动，无需下肢假肢”。
- **物理与器具细节勘误收紧**　统一区分“替代真实膝关节的机械膝”与“带大腿围带与侧支条的随动铰链”，明确无接受腔骨整合假肢不存在口缘限位并补全载荷/振动回传路径；细化电动轮椅单侧离合复位且无联锁时的机械松闸与失电抱闸情形、杖/拐外撑滑移的横向阻挡条件、被背者后倾力矩与仰卧卷腹运动趋势、战斗远端受击的人体与假肢后果表述；补充“幻肢痛与残端痛按感知部位区分，可同时出现”及“幻肢感可与真实残余肌肉收缩同时出现”。
- **题材与类型文件微调**　`genre-adaptation.md` 明确题材名称本身不增减器具、不改变身体结构、不规定移动方式或使用频率；`hip-disarticulation-single.md` 拆分“运动来源区分”与“真实感觉”条目（15 份类型文件共 **319 条**事实、**172 组**证伪）。

## 核心定位与原则

两套技能均采用纯 Markdown，不依赖第三方库。结构与镜像校验使用 Python 标准库。

### `amputee-character-writing`（L1 物理事实核）

只处理与肢体缺失相关的解剖、生理、受力、穿脱、器具和世界设定。

1. **按实际条件判断**　身体结构允许、本人会操作、当下成功分别判断。接触、穿戴、持有、承重与控制可能同时发生，只有要求互斥时才构成冲突。
2. **保留信息差**　人物能看到或感知的内容可能有限。省略中间步骤、猜测、误判、隐瞒或转述本身不构成物理矛盾。
3. **尊重世界设定**　显式设定只改写声明范围，兼容硬规则、软规则、无代价能力和完全恢复。未改写处沿用物理基线。
4. **保持创作自由**　文风、视角、人物关系、行动选择、尺度与结局依照委托。核查留在幕后，术语可按语境转译，正文无需讲解力学过程。

### `amputee-prose-deai`（表达层去 AI 化与文风校准）

只处理表达层自然度与文风对齐，不介入 L1 物理裁定，不预设单一文风。

1. **硬事实绝对只读**　平面、留存部位、先天/后天属性、左右侧别、接触与受力、穿戴层次、器具停放、排除项、信息差与设定边界全部锁定，绝不为修辞或去重复而虚化或篡改。
2. **先锚风格，再清惯性**　有前文或样文时抽取六维文风指纹并建免杀白名单，无前文时按题材与委托初始化基线；保留古风、武侠、抒情、口语吐槽、专业术语视角等合理风格。
3. **区分润色与熔断**　遇纯物理审校、变体比较、只改物理错处、只改标点或时态、禁止扩写等强保真委托，或检出实质物理穿帮与冲突时，立即停手或交回 `amputee-character-writing` / 委托人处理。
4. **表达层零越权**　润色与顺句不增删桥段、不改变行动结果或人物关系；非诊断委托直接交付正文，不输出评课、说明或修改理由。

## 仓库目录结构（共 39 个技能文件）

```text
.
├── README.md                                        # 仓库说明、安装指引与版本记录
├── AGENTS.md                                        # 仓库与工作区维护规范及验收流程
├── .gitattributes
├── .gitignore
├── amputee-character-writing/                       # 技能 1：L1 物理事实核（共 32 个 Markdown 文件）
│   ├── SKILL.md                                     # 主入口（定位与零干预、事实基线、设定自洽、映射与幕后核查，150 行）
│   └── references/
│       ├── hip-disarticulation-single.md            # 单侧髋离断（髋关节离断）
│       ├── hip-disarticulation-bilateral.md         # 双侧髋离断（髋关节离断）
│       ├── transfemoral-single.md                   # 单侧大腿截肢（膝上截肢）
│       ├── transfemoral-bilateral.md                # 双侧大腿截肢（膝上截肢）
│       ├── transtibial-single.md                    # 单侧小腿截肢（膝下截肢，已登记可选）
│       ├── transtibial-bilateral.md                 # 双侧小腿截肢（膝下截肢，已登记可选）
│       ├── shoulder-disarticulation-single.md       # 单侧肩离断（肩关节离断）
│       ├── shoulder-disarticulation-bilateral.md    # 双侧肩离断（肩关节离断）
│       ├── transhumeral-single.md                   # 单侧上臂截肢（肘上截肢）
│       ├── transhumeral-bilateral.md                # 双侧上臂截肢（肘上截肢）
│       ├── transradial-single.md                    # 单侧前臂截肢（肘下截肢，已登记可选）
│       ├── transradial-bilateral.md                 # 双侧前臂截肢（肘下截肢，已登记可选）
│       ├── single-upper-single-lower.md             # 单上下肢截肢（一侧上肢加一侧下肢，同侧/异侧）
│       ├── triple-limb.md                           # 三肢截肢（A 类单手 / B 类单腿）
│       ├── quadruple-limb.md                        # 四肢截肢（含高低平面混合规则）
│       ├── extended-planes.md                       # 表外延伸截肢平面代理与差异指南（8 类）
│       ├── device-loss.md                           # 失去辅具时的结构替代矩阵
│       ├── clothing.md                              # 服装几何拓扑与辅具耦合
│       ├── daily-environments.md                    # 常见环境、日常操作、起居及多人协作
│       ├── adult-writing.md                         # 情欲与亲密场景物理、生理与状态连续性
│       ├── genre-adaptation.md                      # 多题材接口、多种族部位与设定自洽约束
│       ├── combat.md                                # 战斗目标、轨迹、接触与逐类型力学
│       └── devices/                                 # 9 类器具文件（各含 4 要素）
│           ├── elbow-crutches.md                    # 肘拐（前臂拐）
│           ├── axillary-crutches.md                 # 腋拐
│           ├── upper-limb-prostheses.md             # 上肢假肢
│           ├── lower-limb-prostheses.md             # 下肢假肢
│           ├── manual-wheelchairs.md                # 手动轮椅
│           ├── power-wheelchairs.md                 # 电动轮椅
│           ├── canes-and-walkers.md                 # 手杖与助行器（各含一套 4 要素）
│           ├── transfer-boards.md                   # 转移板
│           └── residual-limb-socks-and-liners.md    # 残肢袜套、内衬与接受腔界面耗材
└── amputee-prose-deai/                              # 技能 2：表达层去 AI 化与文风校准（共 7 个 Markdown 文件）
    ├── SKILL.md                                     # 主入口（职责边界、裁决优先级、工作模式、映射与幕后复核，80 行）
    └── references/
        ├── amputee-ai-artifacts.md                  # 截肢小说 6 类专属 AI 病灶与转译指南
        ├── structural-and-lexical-deai.md           # 通用结构、词法去 AI 化与防矫枉过正
        ├── dialogue-and-pov.md                      # 对话、视角与叙述腔调校准
        ├── style-extraction.md                      # 六维文风指纹提取与前文对齐协议
        ├── genre-style-boundaries.md                # 六大常见题材分界与特殊视角/人设豁免
        └── fact-lock-protocol.md                    # 事实锁解析、显性/幕后分层与物理初稿协同润色协议
```

- **`amputee-character-writing`**：**15 个类型文件**统一采用 4 栏结构（共 **319 条**事实条目、**172 组**证伪条目）；**9 个器具文件**统一采用 4 要素结构（`canes-and-walkers.md` 含手杖与助行器两套）。
- **`amputee-prose-deai`**：**6 份引用文件**按各自分工统一采用 4 栏结构（`识别机理 / 改写原则 / 反误杀边界 / 事实保真或防矫枉过正` 等固定分栏），与 `amputee-character-writing` 的物理基线保持零冲突。

---

## 快速安装与部署

### 1. 一次拉取全部两个技能

```bash
git clone --branch main --single-branch https://github.com/suhuicongzhi123/skills---.git
cd skills---
```

拉取后仓库根目录直接包含 `amputee-character-writing/` 与 `amputee-prose-deai/` 两套完整技能。如仅需历史上只包含物理技能的早期单技能版本，可改用标签 `amputee-character-writing-v4.3.0`。

### 2. 一键部署全部两个技能

将仓库内的 `amputee-character-writing/` 与 `amputee-prose-deai/` 目录复制到下列位置之一。若已有本地修改，先比较差异，避免覆盖。

| 范围 | 部署后的入口 |
|---|---|
| 当前用户 | `~/.agents/skills/amputee-character-writing/SKILL.md` 与 `~/.agents/skills/amputee-prose-deai/SKILL.md` |
| 单个项目 | `<项目根目录>/.agents/skills/amputee-character-writing/SKILL.md` 与 `<项目根目录>/.agents/skills/amputee-prose-deai/SKILL.md` |

在仓库根目录执行下列命令，可将两套技能的入口和全部引用文件同时安装到当前用户目录（只需单套时从 `$skills` / `for skill` 中移除另一项即可）。同名文件会被覆盖。若从早期版本升级，核对下方校验结果后再处理遗留文件。

**Windows PowerShell**

```powershell
$skills = @{
    "amputee-character-writing" = @(".", "references", "references/devices")
    "amputee-prose-deai"        = @(".", "references")
}
foreach ($name in $skills.Keys) {
    $target = Join-Path $env:USERPROFILE ".agents/skills/$name"
    foreach ($part in $skills[$name]) {
        $source = Join-Path "./$name" $part
        $dest = Join-Path $target $part
        New-Item -ItemType Directory -Force -Path $dest | Out-Null
        Get-ChildItem -LiteralPath $source -File -Filter "*.md" | Copy-Item -Destination $dest -Force
    }
}
```

**macOS / Linux**

```bash
for name in amputee-character-writing amputee-prose-deai; do
    target="$HOME/.agents/skills/$name"
    mkdir -p "$target/references"
    cp "$name/SKILL.md" "$target/"
    cp "$name/references/"*.md "$target/references/"
done
mkdir -p "$HOME/.agents/skills/amputee-character-writing/references/devices"
cp amputee-character-writing/references/devices/*.md "$HOME/.agents/skills/amputee-character-writing/references/devices/"
```

### 3. 使用与按需加载

**物理核查（[`amputee-character-writing/SKILL.md`](./amputee-character-writing/SKILL.md)）**：按人物与动作选取相关段落。复合缺失先读复合类型，再按各侧实际平面取基础文件。表外平面按实际结构覆写。

- [日常环境](./amputee-character-writing/references/daily-environments.md) 第 6 节处理取放、清洁、触屏和饮食，第 7 节处理门、家具、转移与卧位。
- [服装](./amputee-character-writing/references/clothing.md) 处理穿脱、衣物受力、拉链和衣袋。[战斗](./amputee-character-writing/references/combat.md) 处理目标、轨迹、接触和攻防中的部位占用。
- 仅作背景的器具只延续位置。临时换手或卸力不自动触发失具，计划性脱具且无替代需求时跳过失具文件。
- 初稿只取相关正向事实，复核已有文字时再查适用的反例。引用文件中提到的物件不会触发连锁加载。

**去 AI 化与文风校准（[`amputee-prose-deai/SKILL.md`](./amputee-prose-deai/SKILL.md)）**：按任务特征只加载对应引用文件，不为排除无关情况全量通读。

- 涉及身体/器具描写、代偿动作或配角反应查 [amputee-ai-artifacts.md](./amputee-prose-deai/references/amputee-ai-artifacts.md)；处理结构均质、段尾升华、重复与防矫枉过正查 [structural-and-lexical-deai.md](./amputee-prose-deai/references/structural-and-lexical-deai.md)。
- 含大段对话、有限视角或心理描写查 [dialogue-and-pov.md](./amputee-prose-deai/references/dialogue-and-pov.md)；续写与样文对齐查 [style-extraction.md](./amputee-prose-deai/references/style-extraction.md)；非中性题材与特殊人设反误杀查 [genre-style-boundaries.md](./amputee-prose-deai/references/genre-style-boundaries.md)；接收物理初稿、带事实锁润色或局部单句顺句查 [fact-lock-protocol.md](./amputee-prose-deai/references/fact-lock-protocol.md)。
- **推荐双技能协作流程**：① 物理基线初稿 / 约束核定（`amputee-character-writing`） → ② 带事实锁润色与防底本回渗转译（`amputee-prose-deai`） → ③ 如终审有局部回修，仅对回修的 1–2 句做局部单句顺句。纯物理审校、变体比较、只改标点或时态、禁止扩写等强保真任务跳过表达润色。

## 分支策略与版本记录

### 分支说明

| 分支 | 定位 | 当前对齐内容 |
|---|---|---|
| `main` | 稳定主线发布分支 | `amputee-character-writing`（v4.3.0） + `amputee-prose-deai`（2026-12-23 双技能联动优化版） |
| `preview` | 预发布验证分支 | `amputee-character-writing`（v4.3.0） + `amputee-prose-deai`（2026-12-23 双技能联动优化版） |
| `develop` | 日常开发与集成主线 | `amputee-character-writing`（v4.3.0） + `amputee-prose-deai`（2026-12-23 双技能联动优化版） |

### 版本演进（`amputee-prose-deai`）

- **2026-12-23 双技能联动优化版**（首次合入发布仓库 · 7 文件版）
  - 入口 80 行映射 6 份引用（清单 SHA-256 `e953293a817cfca250da39f1f73a49c3d521f399610bf58a9d3c9e9cb79d6bb7`）。
  - 补齐事实锁“本段显性锚点 vs 幕后约束”分层、局部单句顺句消化医学档案前缀两分规则、模糊日常略写防歧义转译与实质穿帮熔断边界、双技能并载与承接物理初稿防底本词库回渗、新角色首秀必要清晰度锚点反误杀（含遮挡禁透视边界）及按需加载表收窄。
  - 历史记录：首次建立时（7 文件，入口 80 行）清单 SHA-256 为 `ce6fd1d8699765ad2253bbf622275214ae808adcbd3cf6e954f8bd57c96f1434`。

### 版本演进（`amputee-character-writing`）

- **[`amputee-character-writing-v4.3.0`](#amputee-character-writing-v430-更新说明)**（委托排除范围与幕后隔离强化、泛称拐杖与单腿跳统一、随动铰链/骨整合/离合抱闸等物理细化）
  - 保留 32 份技能文件及原有安装路径，更新 24 份文件（+63 / -54 行）。入口为 150 行。15 份类型文件共 319 条事实、172 组证伪。
  - [查看与 v4.2.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.2.0...amputee-character-writing-v4.3.0)

- **`amputee-character-writing-v4.2.0`**（全库 32 文件细化、环境与器具力学补强、状态连续性收紧）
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
# 1. 基础结构、编码（UTF-8 无 BOM / LF）与文件数量校验（两套技能共 39 个 Markdown）
python -c "from pathlib import Path; specs=[('amputee-character-writing',32,9),('amputee-prose-deai',7,None)]; [((f:=list(Path(n).rglob('*.md'))), (_ for _ in ()).throw(AssertionError((n,len(f)))) if len(f)!=cnt else None, (_ for _ in ()).throw(AssertionError('examples')) if (Path(n)/'examples').exists() else None, (_ for _ in ()).throw(AssertionError('entry>200')) if len((Path(n)/'SKILL.md').read_text(encoding='utf-8').splitlines())>200 else None, (_ for _ in ()).throw(AssertionError('devices')) if dev is not None and len(list((Path(n)/'references/devices').glob('*.md')))!=dev else None, (_ for _ in ()).throw(AssertionError('encoding')) if any(p.read_bytes().startswith(b'\xef\xbb\xbf') or b'\r\n' in p.read_bytes() for p in f) else None) for n,cnt,dev in specs]; print('BASIC_STRUCTURE_OK', 39)"

# 2. 与用户级部署副本的逐文件 SHA-256 及清单摘要一致性校验
python -c "from pathlib import Path; import hashlib; h=lambda r:{p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(r.rglob('*.md'), key=lambda q:q.relative_to(r).as_posix())}; m=lambda d:hashlib.sha256(('\n'.join(f'{d[k]}  {k}' for k in sorted(d))+'\n').encode('utf-8')).hexdigest(); [((x:=h(Path(n))),(y:=h(Path.home()/'.agents/skills'/n)), (_ for _ in ()).throw(AssertionError((n,sorted(set(x)-set(y)),sorted(set(y)-set(x)),sorted(k for k in set(x)&set(y) if x[k]!=y[k])))) if x!=y else None, print('MIRROR_MATCH',n,len(x),m(x))) for n in ('amputee-character-writing','amputee-prose-deai')]"
```
