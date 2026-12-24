# 截肢者虚构创作三件套技能库（amputee-character-writing & amputee-prose-deai & amputee-devotee-writing）

本仓库收录并同步发布三套可独立使用、亦可分层协同的中文虚构创作技能（不含视觉提示词技能）：

- **[`amputee-character-writing`](./amputee-character-writing/SKILL.md)**（32 个文件，v4.4.0）：**L1 物理事实核**，核对含截肢或先天肢体缺如角色的身体、动作、辅具、穿戴和世界设定的物理一致性，并在全新创作未明示取向时做简短中性取向分流，支持创作、续写、改写与审校。
- **[`amputee-prose-deai`](./amputee-prose-deai/SKILL.md)**（7 个文件，v1.1.0）：**表达层去 AI 化与文风校准**，消除通用及截肢题材特有的 AI 写作惯性，支持直写/续写、带事实锁润色、局部单句顺句与纯诊断，并兼容慕残视角的正当细节聚焦反误杀。
- **[`amputee-devotee-writing`](./amputee-devotee-writing/SKILL.md)**（7 个文件，v1.0.0）：**慕残取向专精创作指导**，仅用于明确含慕残者性取向、残肢审美吸引或相关合意亲密与暗黑关系张力的成年人虚构文学创作，提供人物心理光谱、截肢方主体性、物理真实感官聚焦、多题材语域转译与专属 AI 病灶纠偏。

拉取本仓库主线分支即可**一次性获取全部三套技能**（共 **46 个 Markdown 文件**）。现实题材和非现实设定均可使用。

**当前同步** [主线 `main`](https://github.com/suhuicongzhi123/skills---/tree/main) · [物理技能入口](./amputee-character-writing/SKILL.md) · [去 AI 化技能入口](./amputee-prose-deai/SKILL.md) · [慕残创作入口](./amputee-devotee-writing/SKILL.md) · [安装与部署](#快速安装与部署) · [版本记录](#分支策略与版本记录)

## 最新更新说明

本次同步新增独立专精技能 **`amputee-devotee-writing` v1.0.0**（7 个 Markdown 文件，清单 SHA-256 `86c785630d6a585412b3b37fbc9cad3509032a4dcef9131595d49451fb029e1f`），并将 **`amputee-character-writing`** 升级至 **v4.4.0**（32 个 Markdown 文件，清单 SHA-256 `187a7da6aa828b4f6c2f1243d3d4f0219db54b1f4c48ff3c4aa403be52abd638`）、将 **`amputee-prose-deai`** 升级至 **v1.1.0**（7 个 Markdown 文件，清单 SHA-256 `b9c3d7edd396d1d71b6fb0c9ad02a440904868043baa3dc55cbc48b1f93eb3e8`）。用户拉取 `main` / `preview` / `develop` 任一分支均可直接获得全部三套技能（共 46 个文件）。

### 新增独立技能：`amputee-devotee-writing` v1.0.0（慕残取向专精创作指导）

- **严格显式触发与成年人虚构安全红线**：仅在委托明确涉及慕残取向、承接已确立慕残取向的前文或经初期取向确认选定后加载，严禁向普通截肢题材或常规非慕残情感戏扩散慕残凝视；限定成年人虚构叙事，严禁任何现实致残、自残诱导、非成年人内容、现实诊疗及非合意性侵害、致人失能侵害、非法拘禁施虐或违法施害实操描写。
- **跨技能冲突裁决优先级**：固定为 `委托明确边界与安全红线 > L1 物理事实与状态连续性（amputee-character-writing） > 人物心理逻辑与慕残关系张力（本技能） > 表达层文风与去 AI 化（amputee-prose-deai）`。
- **全光谱立体建构**：6 份引用覆盖慕残方吸引源与自我认知光谱（打破“非魔即圣”与单一创伤归因）、截肢方主体性与反向掌控/试探/边界反应（反工具化、反无端弱化与反客服知情同意播报）、视线调度与物理真实感官落点（脱具声响/压痕/温差/重心借力，禁假体温与幻肢实触）、暗黑凝视压迫与器具控制权博弈（器具移位不得凭空剥夺尚存肢体能力）、清水/都市/亲密/暗黑尺度及古风民国架空去现代亚文化词层转译，以及 6 类慕残专属 AI 病灶纠偏与防新型慕残模板腔。
- **双分物理边界与纯诊断/强保真规则**：切分“未授权改物理时遇硬冲突须熔断回交”与“委托明确要求同步修正迎合凝视型物理/能力失真时按 L1 基线同步改写”；支持纯诊断（不改正文）并严守只改标点/禁止扩写等强保真禁区。

### `amputee-character-writing` v4.4.0 更新说明

- **新增“初期创作取向确认”强触发中性分流条款**：在 `SKILL.md`（151 行）明确规定，开启全新创作（含短片段、单段试写、开篇起稿及不承接前情的独立新片段）时，只要委托未明示创作取向（仅指定题材、设定或物理动作条件亦属未明示），动笔前先暂停出稿并用简短、中性的一轮提问确认采用常规（非慕残）叙事还是包含慕残创作取向；确认前不预先试写正文、不提供默认样稿，不在提问中夹带内部技能名或物理核查说明。
- **严密豁免与幕后路由分工**：纯审校、变体比较、获准改写、承接已有前文的续写、同会话已明确创作取向的连续片段，以及委托已明示常规/非慕残/无慕残或慕残取向的任务，均直接按委托执行不重复提问；确认或明示含慕残取向时在幕后按需加载 `amputee-devotee-writing`，并明确 `references/adult-writing.md` 与 `amputee-devotee-writing` 的三场景分工（常规亲密仅用前者、清水慕残仅用后者、慕残且含成人亲密/裸露时二者协同叠加）。文件总数（32 份）、15 份类型文件（319 条事实、172 组证伪）与 9 份器具文件均保持完整不变。

### `amputee-prose-deai` v1.1.0 更新说明

- **单列慕残创作取向反误杀与协同兼容**：在 `SKILL.md`（维持 80 行）、`references/amputee-ai-artifacts.md`、`references/genre-style-boundaries.md` 与 `references/style-extraction.md` 中，将“慕残创作取向（仅限委托或协同技能明示时）”独立成条并纳入按需加载条件，覆盖清水暗涌、情感亲密与暗黑边界博弈全光谱，保留贴合当前慕残视角真实注意力偏置且严守遮挡与物理界面的正当细节聚焦，不被误杀为无功能身体打卡。
- **防扩散与四类病灶口径对齐**：明确普通截肢文本与常规非慕残情感戏严禁套用此豁免，且无关旁白打卡、透视遮挡与低质零件陈列堆砌仍须清除；统一同步清除圣洁化漂白、怜悯替代吸引与道德说教、油腻感官套话/新型慕残模板腔与脸谱物化，以及非现代语境或非自白场景下硬塞进正文的现代亚文化理论标签。

## 核心定位与原则

三套技能均采用纯 Markdown，不依赖第三方库。结构与镜像校验使用 Python 标准库。

### `amputee-character-writing`（L1 物理事实核）

只处理与肢体缺失相关的解剖、生理、受力、穿脱、器具和世界设定（全新创作动笔前仅按初期取向确认条款做中性分流）。

1. **按实际条件判断**　身体结构允许、本人会操作、当下成功分别判断。接触、穿戴、持有、承重与控制可能同时发生，只有要求互斥时才构成冲突。
2. **保留信息差**　人物能看到或感知的内容可能有限。省略中间步骤、猜测、误判、隐瞒或转述本身不构成物理矛盾。
3. **尊重世界设定**　显式设定只改写声明范围，兼容硬规则、软规则、无代价能力和完全恢复。未改写处沿用物理基线。
4. **保持创作自由**　文风、视角、人物关系、行动选择、尺度与结局依照委托。核查留在幕后，术语可按语境转译，正文无需讲解力学过程。

### `amputee-prose-deai`（表达层去 AI 化与文风校准）

只处理表达层自然度与文风对齐，不介入 L1 物理裁定，不预设单一文风。

1. **硬事实绝对只读**　平面、留存部位、先天/后天属性、左右侧别、接触与受力、穿戴层次、器具停放、排除项、信息差与设定边界全部锁定，绝不为修辞或去重复而虚化或篡改。
2. **先锚风格，再清惯性**　有前文或样文时抽取六维文风指纹并建免杀白名单，无前文时按题材与委托初始化基线；保留古风、武侠、抒情、口语吐槽、专业术语视角与委托明示的慕残视角聚焦。
3. **区分润色与熔断**　遇纯物理审校、变体比较、只改物理错处、只改标点或时态、禁止扩写等强保真委托，或检出实质物理穿帮与冲突时，立即停手或交回 `amputee-character-writing` / 委托人处理。
4. **表达层零越权**　润色与顺句不增删桥段、不改变行动结果或人物关系；非诊断委托直接交付正文，不输出评课、说明或修改理由。

### `amputee-devotee-writing`（慕残取向专精创作指导）

只处理明确含慕残者性取向、残肢审美吸引或相关合意亲密与暗黑关系张力的成年人虚构文学创作。

1. **显式触发与零串味**　仅在委托明确含慕残取向、承接既定慕残前文或经初期取向确认选定后加载；普通截肢题材与常规非慕残情感戏严禁扩散慕残凝视。
2. **合规红线与物理零越权**　限定成年人虚构叙事，严格区分慕残吸引与致残/自残诱导及非合意侵害；所有解剖、遮挡、穿脱与生理边界完全服从 `amputee-character-writing`。
3. **承认真实吸引与双主体立体**　拒绝圣洁化漂白、怜悯替代吸引与道德说教；慕残方打破“非魔即圣”与单一创伤归因，截肢方保持独立主体性与真实回应。
4. **语域自洽与防新型模板腔**　古风、武侠、民国与架空彻底消化现代亚文化术语，先天肢体缺如禁用后天创伤词，警惕复刻固定油腻微动作套话。

## 仓库目录结构（共 46 个技能文件）

```text
.
├── README.md                                            # 仓库说明、安装指引与版本记录
├── AGENTS.md                                            # 仓库与工作区维护规范及验收流程
├── .gitattributes
├── .gitignore
├── amputee-character-writing/                           # 技能 1：L1 物理事实核（共 32 个 Markdown 文件）
│   ├── SKILL.md                                         # 主入口（定位与取向分流、事实基线、设定自洽、映射与幕后核查，151 行）
│   └── references/
│       ├── hip-disarticulation-single.md                # 单侧髋离断（髋关节离断）
│       ├── hip-disarticulation-bilateral.md             # 双侧髋离断（髋关节离断）
│       ├── transfemoral-single.md                       # 单侧大腿截肢（膝上截肢）
│       ├── transfemoral-bilateral.md                    # 双侧大腿截肢（膝上截肢）
│       ├── transtibial-single.md                        # 单侧小腿截肢（膝下截肢，已登记可选）
│       ├── transtibial-bilateral.md                     # 双侧小腿截肢（膝下截肢，已登记可选）
│       ├── shoulder-disarticulation-single.md           # 单侧肩离断（肩关节离断）
│       ├── shoulder-disarticulation-bilateral.md        # 双侧肩离断（肩关节离断）
│       ├── transhumeral-single.md                       # 单侧上臂截肢（肘上截肢）
│       ├── transhumeral-bilateral.md                    # 双侧上臂截肢（肘上截肢）
│       ├── transradial-single.md                        # 单侧前臂截肢（肘下截肢，已登记可选）
│       ├── transradial-bilateral.md                     # 双侧前臂截肢（肘下截肢，已登记可选）
│       ├── single-upper-single-lower.md                 # 单上下肢截肢（一侧上肢加一侧下肢，同侧/异侧）
│       ├── triple-limb.md                               # 三肢截肢（A 类单手 / B 类单腿）
│       ├── quadruple-limb.md                            # 四肢截肢（含高低平面混合规则）
│       ├── extended-planes.md                           # 表外延伸截肢平面代理与差异指南（8 类）
│       ├── device-loss.md                               # 失去辅具时的结构替代矩阵
│       ├── clothing.md                                  # 服装几何拓扑与辅具耦合
│       ├── daily-environments.md                        # 常见环境、日常操作、起居及多人协作
│       ├── adult-writing.md                             # 情欲与亲密场景物理、生理与状态连续性
│       ├── genre-adaptation.md                          # 多题材接口、多种族部位与设定自洽约束
│       ├── combat.md                                    # 战斗目标、轨迹、接触与逐类型力学
│       └── devices/                                     # 9 类器具文件（各含 4 要素）
│           ├── elbow-crutches.md                        # 肘拐（前臂拐）
│           ├── axillary-crutches.md                     # 腋拐
│           ├── upper-limb-prostheses.md                 # 上肢假肢
│           ├── lower-limb-prostheses.md                 # 下肢假肢
│           ├── manual-wheelchairs.md                    # 手动轮椅
│           ├── power-wheelchairs.md                     # 电动轮椅
│           ├── canes-and-walkers.md                     # 手杖与助行器（各含一套 4 要素）
│           ├── transfer-boards.md                       # 转移板
│           └── residual-limb-socks-and-liners.md        # 残肢袜套、内衬与接受腔界面耗材
├── amputee-prose-deai/                                  # 技能 2：表达层去 AI 化与文风校准（共 7 个 Markdown 文件）
│   ├── SKILL.md                                         # 主入口（职责边界、裁决优先级、工作模式、映射与幕后复核，80 行）
│   └── references/
│       ├── amputee-ai-artifacts.md                      # 截肢小说 6 类专属 AI 病灶与转译指南（含慕残反误杀兼容）
│       ├── structural-and-lexical-deai.md               # 通用结构、词法去 AI 化与防矫枉过正
│       ├── dialogue-and-pov.md                          # 对话、视角与叙述腔调校准
│       ├── style-extraction.md                          # 六维文风指纹提取与前文对齐协议
│       ├── genre-style-boundaries.md                    # 六大常见题材分界与特殊视角/人设豁免（含慕残独立条目）
│       └── fact-lock-protocol.md                        # 事实锁解析、显性/幕后分层与物理初稿协同润色协议
└── amputee-devotee-writing/                             # 技能 3：慕残取向专精创作指导（共 7 个 Markdown 文件）
    ├── SKILL.md                                         # 主入口（职责边界与合规红线、跨技能优先级、工作模式、映射与复核，64 行）
    └── references/
        ├── attraction-and-psychology.md                 # 慕残方心理光谱与吸引源建模
        ├── amputee-subjectivity-and-dynamics.md         # 截肢方主体性与双方关系光谱
        ├── sensory-focus-and-gaze.md                    # 视线调度、感官聚焦与物理真实落点
        ├── dark-tension-and-boundaries.md               # 暗黑张力、执念与边界博弈
        ├── genre-tone-and-scale.md                      # 多题材语域、时代转译与尺度适配
        └── devotee-ai-artifacts.md                      # 慕残题材 6 类专属 AI 病灶与纠偏指南
```

- **`amputee-character-writing`**：**15 个类型文件**统一采用 4 栏结构（共 **319 条**事实条目、**172 组**证伪条目）；**9 个器具文件**统一采用 4 要素结构（`canes-and-walkers.md` 含手杖与助行器两套）。
- **`amputee-prose-deai`**：**6 份引用文件**按各自分工统一采用 4 栏结构，与物理核和慕残取向技能保持零冲突。
- **`amputee-devotee-writing`**：**6 份引用文件**统一采用 4 栏结构，完整覆盖合意亲密与暗黑张力全光谱，严守 L1 物理基线与合规红线。

---

## 快速安装与部署

### 1. 一次拉取全部三套技能

```bash
git clone --branch main --single-branch https://github.com/suhuicongzhi123/skills---.git
cd skills---
```

拉取后仓库根目录直接包含 `amputee-character-writing/`、`amputee-prose-deai/` 与 `amputee-devotee-writing/` 三套完整技能。如仅需历史上只包含物理技能的早期单技能版本，可改用标签 `amputee-character-writing-v4.3.0`。

### 2. 一键部署全部三套技能

将仓库内的 `amputee-character-writing/`、`amputee-prose-deai/` 与 `amputee-devotee-writing/` 目录复制到下列位置之一。若已有本地修改，先比较差异，避免覆盖。

| 范围 | 部署后的入口 |
|---|---|
| 当前用户 | `~/.agents/skills/amputee-character-writing/SKILL.md`、`~/.agents/skills/amputee-prose-deai/SKILL.md` 与 `~/.agents/skills/amputee-devotee-writing/SKILL.md` |
| 单个项目 | `<项目根目录>/.agents/skills/amputee-character-writing/SKILL.md`、`<项目根目录>/.agents/skills/amputee-prose-deai/SKILL.md` 与 `<项目根目录>/.agents/skills/amputee-devotee-writing/SKILL.md` |

在仓库根目录执行下列命令，可将三套技能的入口和全部引用文件同时安装到当前用户目录（只需部分技能时从 `$skills` / `for name` 中移除无关项即可）。同名文件会被覆盖。若从早期版本升级，核对下方校验结果后再处理遗留文件。

**Windows PowerShell**

```powershell
$skills = @{
    "amputee-character-writing" = @(".", "references", "references/devices")
    "amputee-prose-deai"        = @(".", "references")
    "amputee-devotee-writing"   = @(".", "references")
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
for name in amputee-character-writing amputee-prose-deai amputee-devotee-writing; do
    target="$HOME/.agents/skills/$name"
    mkdir -p "$target/references"
    cp "$name/SKILL.md" "$target/"
    cp "$name/references/"*.md "$target/references/"
done
mkdir -p "$HOME/.agents/skills/amputee-character-writing/references/devices"
cp amputee-character-writing/references/devices/*.md "$HOME/.agents/skills/amputee-character-writing/references/devices/"
```

### 3. 使用与三技能分层协同

**物理核查（[`amputee-character-writing/SKILL.md`](./amputee-character-writing/SKILL.md)）**：全新创作且未明示取向时先做一轮简短中性取向确认；确认或豁免后按人物与动作选取相关段落。复合缺失先读复合类型，再按各侧实际平面取基础文件，表外平面按实际结构覆写。

- [日常环境](./amputee-character-writing/references/daily-environments.md) 第 6 节处理取放、清洁、触屏和饮食，第 7 节处理门、家具、转移与卧位。
- [服装](./amputee-character-writing/references/clothing.md) 处理穿脱、衣物受力、拉链和衣袋。[战斗](./amputee-character-writing/references/combat.md) 处理目标、轨迹、接触和攻防中的部位占用。[成人向物理](./amputee-character-writing/references/adult-writing.md) 仅在涉及情欲、性爱、亲密性张力或成人向裸露时叠加。
- 初稿只取相关正向事实，复核已有文字时再查适用的反例。引用文件中提到的物件不会触发连锁加载。

**慕残取向创作（[`amputee-devotee-writing/SKILL.md`](./amputee-devotee-writing/SKILL.md)）**：仅在委托明示、承接慕残前文或经初期取向确认选定后按需加载，不为排除无关场景全量通读。

- 慕残方心理光谱与吸引源查 [attraction-and-psychology.md](./amputee-devotee-writing/references/attraction-and-psychology.md)；截肢方主体回应与自然合意查 [amputee-subjectivity-and-dynamics.md](./amputee-devotee-writing/references/amputee-subjectivity-and-dynamics.md)；视线调度与物理真实感官落点查 [sensory-focus-and-gaze.md](./amputee-devotee-writing/references/sensory-focus-and-gaze.md)。
- 暗黑压迫、执念与边界博弈查 [dark-tension-and-boundaries.md](./amputee-devotee-writing/references/dark-tension-and-boundaries.md)；尺度与古风/民国/架空转译查 [genre-tone-and-scale.md](./amputee-devotee-writing/references/genre-tone-and-scale.md)；改稿纠偏与纯诊断查 [devotee-ai-artifacts.md](./amputee-devotee-writing/references/devotee-ai-artifacts.md)。

**去 AI 化与文风校准（[`amputee-prose-deai/SKILL.md`](./amputee-prose-deai/SKILL.md)）**：按任务特征只加载对应引用文件。

- 涉及身体/器具描写、代偿动作或配角反应查 [amputee-ai-artifacts.md](./amputee-prose-deai/references/amputee-ai-artifacts.md)；结构均质、段尾升华、重复与防矫枉过正查 [structural-and-lexical-deai.md](./amputee-prose-deai/references/structural-and-lexical-deai.md)；对话与视角查 [dialogue-and-pov.md](./amputee-prose-deai/references/dialogue-and-pov.md)；续写与样文对齐查 [style-extraction.md](./amputee-prose-deai/references/style-extraction.md)；题材、特殊人设与慕残取向反误杀查 [genre-style-boundaries.md](./amputee-prose-deai/references/genre-style-boundaries.md)；带事实锁润色与局部单句顺句查 [fact-lock-protocol.md](./amputee-prose-deai/references/fact-lock-protocol.md)。
- **推荐三技能分层协作流程**：① 初期取向确认与物理基线核定（`amputee-character-writing`） → ② 若确认含慕残取向，叠加心理光谱、主体互动与张力建构（`amputee-devotee-writing`） → ③ 带事实锁润色、文风对齐与防底本词库回渗转译（`amputee-prose-deai`） → ④ 如终审有局部物理回修，仅对回修的 1–2 句做局部单句顺句。常规非慕残创作全程不加载 `amputee-devotee-writing`；纯物理审校、变体比较、只改标点或时态、禁止扩写等强保真任务跳过表达润色与慕残创作指导。

## 分支策略与版本记录

### 分支说明

| 分支 | 定位 | 当前对齐内容 |
|---|---|---|
| `main` | 稳定主线发布分支 | `amputee-character-writing`（v4.4.0） + `amputee-prose-deai`（v1.1.0） + `amputee-devotee-writing`（v1.0.0） |
| `preview` | 预发布验证分支 | `amputee-character-writing`（v4.4.0） + `amputee-prose-deai`（v1.1.0） + `amputee-devotee-writing`（v1.0.0） |
| `develop` | 日常开发与集成主线 | `amputee-character-writing`（v4.4.0） + `amputee-prose-deai`（v1.1.0） + `amputee-devotee-writing`（v1.0.0） |

### 版本演进（`amputee-devotee-writing`）

- **[`amputee-devotee-writing-v1.0.0`](#新增独立技能amputee-devotee-writing-v100慕残取向专精创作指导)**（首次正式发布 · 7 文件版）
  - 入口 64 行映射 6 份引用（清单 SHA-256 `86c785630d6a585412b3b37fbc9cad3509032a4dcef9131595d49451fb029e1f`）。
  - 完整覆盖慕残心理光谱、截肢方主体性、物理真实感官落点、暗黑张力与合规红线、多题材语域与先天缺如称谓、6 类专属 AI 病灶纠偏，完成两轮高阶模型盲审清零与 `flash` 25 题 A/C 隔离对照及三技能并载端到端实测。

### 版本演进（`amputee-prose-deai`）

- **[`amputee-prose-deai-v1.1.0`](#amputee-prose-deai-v110-更新说明)**（慕残取向反误杀与协同兼容版 · 7 文件版）
  - 入口 80 行映射 6 份引用（清单 SHA-256 `b9c3d7edd396d1d71b6fb0c9ad02a440904868043baa3dc55cbc48b1f93eb3e8`）。
  - 单列慕残取向全光谱（清水、亲密、暗黑）正当注意力聚焦反误杀并锁死防扩散至普通截肢文本，对齐圣洁漂白、怜悯说教、油腻模板腔/脸谱物化与非现代语境现代亚文化词层清除口径。
- **2026-12-23 双技能联动优化版**（首次合入发布仓库 · 7 文件版）
  - 入口 80 行映射 6 份引用（清单 SHA-256 `e953293a817cfca250da39f1f73a49c3d521f399610bf58a9d3c9e9cb79d6bb7`）。
  - 补齐事实锁“本段显性锚点 vs 幕后约束”分层、局部单句顺句消化医学档案前缀两分规则、模糊日常略写防歧义转译与实质穿帮熔断边界、双技能并载与承接物理初稿防底本词库回渗、新角色首秀必要清晰度锚点反误杀（含遮挡禁透视边界）及按需加载表收窄。
  - 历史记录：首次建立时（7 文件，入口 80 行）清单 SHA-256 为 `ce6fd1d8699765ad2253bbf622275214ae808adcbd3cf6e954f8bd57c96f1434`。

### 版本演进（`amputee-character-writing`）

- **[`amputee-character-writing-v4.4.0`](#amputee-character-writing-v440-更新说明)**（初期创作取向强触发中性分流、跨技能路由衔接与成人向专题分工）
  - 保留 32 份技能文件及原有安装路径，更新 `SKILL.md`（151 行，清单 SHA-256 `187a7da6aa828b4f6c2f1243d3d4f0219db54b1f4c48ff3c4aa403be52abd638`）。15 份类型文件共 319 条事实、172 组证伪。
  - [查看与 v4.3.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.3.0...amputee-character-writing-v4.4.0)

- **`amputee-character-writing-v4.3.0`**（委托排除范围与幕后隔离强化、泛称拐杖与单腿跳统一、随动铰链/骨整合/离合抱闸等物理细化）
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
  - **边界细化与跨文件一致性修正**：明确“物理事实与人物所知”分离及设定自洽约束（兼容硬规则、软规则与无代价/完全恢复）；修正跨文件事实冲突。
  - **同步更新维护规范与三分支发布**：同步更新 `AGENTS.md` 与 `README.md`，完成 `main` / `preview` / `develop` 三分支同步推送与打标。

- **`amputee-character-writing-v3.1.0`**（全库消除额外限制因素 · 34 文件版）
  - 完成全库 32 个业务文件 P0 + P1 + P2 治理，消除距离、地形、安全、体能与停用等额外限制；经对比实测解除隐性轮椅锚定。
- **`amputee-character-writing-v3.0.0`**（正式接管主线 · 34 文件版）
  - 新增成人向与亲密性描写专题 `references/adult-writing.md`，升级残肢形态四轴与自主控制五源归因，完成三分支同步发布。
- **`amputee-character-writing-v2.3.0`**（33 文件版）
  - 全库骨骼与关节解剖术语统一替换为日常身体部位表述，新增题材语境化动态选词规则。
- **`amputee-character-writing-v2.2.0`**（33 文件版）
  - 消除跨文件口径冲突，统一长裤穿脱、分层驾驶、混合悬吊与电动轮椅充电联锁规范，新增 `references/extended-planes.md`。
- **`amputee-character-writing-v2.1.0`**（32 文件版）
  - 首次合入仓库开发线，构建 15 个高低平面类型、9 类辅具专题、穿搭/失具/日常环境/题材适配/战斗核心模块。

---

## 本地结构与镜像校验

完整维护规则与跨文件一致性检查详见 [AGENTS.md](./AGENTS.md)。在仓库根目录可直接执行：

```bash
# 1. 基础结构、编码（UTF-8 无 BOM / LF）与文件数量校验（三套技能共 46 个 Markdown）
python -c "from pathlib import Path; specs=[('amputee-character-writing',32,9),('amputee-prose-deai',7,None),('amputee-devotee-writing',7,None)]; [((f:=list(Path(n).rglob('*.md'))), (_ for _ in ()).throw(AssertionError((n,len(f)))) if len(f)!=cnt else None, (_ for _ in ()).throw(AssertionError('examples')) if (Path(n)/'examples').exists() else None, (_ for _ in ()).throw(AssertionError('entry>200')) if len((Path(n)/'SKILL.md').read_text(encoding='utf-8').splitlines())>200 else None, (_ for _ in ()).throw(AssertionError('devices')) if dev is not None and len(list((Path(n)/'references/devices').glob('*.md')))!=dev else None, (_ for _ in ()).throw(AssertionError('encoding')) if any(p.read_bytes().startswith(b'\xef\xbb\xbf') or b'\r\n' in p.read_bytes() for p in f) else None) for n,cnt,dev in specs]; print('BASIC_STRUCTURE_OK', 46)"

# 2. 与用户级部署副本的逐文件 SHA-256 及清单摘要一致性校验
python -c "from pathlib import Path; import hashlib; h=lambda r:{p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(r.rglob('*.md'), key=lambda q:q.relative_to(r).as_posix())}; m=lambda d:hashlib.sha256(('\n'.join(f'{d[k]}  {k}' for k in sorted(d))+'\n').encode('utf-8')).hexdigest(); [((x:=h(Path(n))),(y:=h(Path.home()/'.agents/skills'/n)), (_ for _ in ()).throw(AssertionError((n,sorted(set(x)-set(y)),sorted(set(y)-set(x)),sorted(k for k in set(x)&set(y) if x[k]!=y[k])))) if x!=y else None, print('MIRROR_MATCH',n,len(x),m(x))) for n in ('amputee-character-writing','amputee-prose-deai','amputee-devotee-writing')]"
```
