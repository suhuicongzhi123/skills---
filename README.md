# 截肢者虚构创作三件套技能库（amputee-character-writing & amputee-prose-deai & amputee-devotee-writing）

本仓库收录并同步发布三套可独立使用、亦可分层协同的中文虚构创作技能（不含视觉提示词技能）：

- **[`amputee-character-writing`](./amputee-character-writing/SKILL.md)**（32 个文件，v4.7.1）：**L1 物理事实核**，核对含截肢或先天肢体缺如角色的身体、动作、辅具、穿戴和世界设定的物理一致性，并在全新创作未明示取向时做简短中性取向分流，支持创作、续写、改写与审校。
- **[`amputee-prose-deai`](./amputee-prose-deai/SKILL.md)**（7 个文件，v1.3.1）：**表达层去 AI 化与文风校准**，消除通用及截肢题材特有的 AI 写作惯性，支持直写/续写、带事实锁润色、局部单句顺句与纯诊断，并兼容慕残视角的正当细节聚焦反误杀。
- **[`amputee-devotee-writing`](./amputee-devotee-writing/SKILL.md)**（7 个文件，v1.2.1）：**慕残取向专精创作指导**，用于明确指定慕残读者取向的虚构作品，区分读者兴趣和场内人物动机，兼顾日常、人物主体性、关系互动、视角与题材语域；获准时在原事件内展开，不限于爱情线。

拉取本仓库主线分支即可**一次性获取全部三套技能**（共 **46 个 Markdown 文件**）。现实题材和非现实设定均可使用。

**当前同步** [主线 `main`](https://github.com/suhuicongzhi123/skills---/tree/main) · [物理技能入口](./amputee-character-writing/SKILL.md) · [去 AI 化技能入口](./amputee-prose-deai/SKILL.md) · [慕残创作入口](./amputee-devotee-writing/SKILL.md) · [安装与部署](#快速安装与部署) · [版本记录](#分支策略与版本记录)

## 最新更新说明（2026-12-30）

本次同步 Kimi 工作区三套技能，共 46 个 Markdown 文件，较 12.26 仓库发布版更新 40 份（26 + 7 + 7）；文件集合、目录结构与安装路径不变，不包含视觉提示词技能。

| 技能 | 当前版本 | 文件数 | 入口行数 | 清单 SHA-256 |
|---|---|---:|---:|---|
| amputee-character-writing | v4.7.1 | 32 | 167 | `d8c72b37ef1d4661275c9ff042139fab6fc79195aabf15c1f0d71c3269a20de8` |
| amputee-prose-deai | v1.3.1 | 7 | 102 | `ed441f0fe7dff91f1bc7b2e0674bf0a69a1b06bcf412df7d91014bae4c131a3a` |
| amputee-devotee-writing | v1.2.1 | 7 | 91 | `d3811bee45e1b430a98b423186396d66d6464ad39b98b181751e32dba0872e51` |

### 角色创作 v4.7.1（26 文件更新）
- 重写髋离断单侧与双侧的形态事实：股骨大转子随股骨缺如，髂嵴、髂前上棘、坐骨结节等骨盆结构留存；体表轮廓由留存骨盆、覆盖组织与当时受压共同决定，区分一时压痕与固有凹陷，并补入侧卧受压区与特殊重建软组织残端的边界。
- 肩离断单侧补齐先天缺如无切口与术前对照、肩峰与胸壁的体表过渡及空袖垂落条件；入口明确“残端”不等于有一截肢段、“胯骨”在髋离断侧仅指留存骨盆骨突。
- 服装、延伸平面与器具条目统一按“常规平面下”限定，表外平面按实际结构覆写；成人向物理专题改称情欲与亲密物理专题，触发项由成人向裸露改为情欲向裸露。
- 入口新增与冲突创作的幕后协同口径：涉显性对抗、有据隐性博弈或言语与得失交锋时按需协同，纯审校、变体比较、只改物理错处与强保真任务不触发冲突推演。

### 去 AI 化 v1.3.1（7 文件更新）
- 入口细化腰胯、胯侧、臀下与离断收口处的转译口径：“胯骨”在髋离断侧仅指留存骨突，避开易与裆下相混的裸“胯下”，古风避用“骨盆/盆骨”，核查词按语境转为自然动作与体感。
- 先天缺如称谓改为只禁止把先天缺如本身写成后天创伤，人物另有手术或伤病时按原文保留；空袖可碰到实物，但不得改写成缺失肢段的接触或传力。
- 精简与合并时回看被删句独有的方位或程度，打卡式反复提及保留原有侧别与部位；纯物理审校与变体比较在独立运行时按物理核查边界说明，不启用表达润色。
- 入口补入与冲突创作的协同口径：直写、续写涉对抗时按需协同，纯对白把局势与动作制约留在幕后；仅润色与纯诊断保护原有对白锋芒、潜台词、胜负与人物所知。

### 慕残取向创作 v1.2.1（7 文件更新）
- 入口标题与启用边界改写，职责与启用边界不再单列合规红线条目，裁决优先级首层统一为“委托明确边界”，第三层补入与冲突创作同层按域协同。
- 感官与选材重写：`sensory-focus-and-gaze.md` 首栏改为“读者审美与人物视角”，新增从线索到猜想、当事人熟悉的感觉等小节；`attraction-and-psychology.md` 新增“从人物自己的体验到读者的发现”。
- `dark-tension-and-boundaries.md` 第四栏改为“委托边界与防反向污染”，明确与通用冲突创作的切割、物理与信息差自洽、不预设道德立场或结局；题材尺度档位去掉成年限定与红线回指。
- 增补“信息随人走”与“熟悉感可以来自任何一处”等跨章承接口径，按叙述者知情范围区分已知、所见与推测。

本次运行 Kimi 三套结构验收脚本：角色创作 32 文件、337 条事实 / 179 组证伪、120 题清单；去 AI 化 7 文件、59 题清单；慕残取向创作 7 文件、50 题清单。全部通过。逐文件 SHA-256 与源目录一致；本轮发布未另行执行完整模型行为实测。

三套技能入口在涉及显性对抗、有据隐性博弈或言语与得失交锋时会按需提及 `amputee-conflict-writing`；该技能不在本仓库发布范围内，三套技能仍可独立运行。

<details>
<summary>2026-12-26 三件套更新说明（历史）</summary>

### 2026-12-26 更新说明（历史）

本次同步 Kimi 工作区三套技能，共 46 个 Markdown 文件，较 12.25 仓库发布版更新 24 份（10 + 7 + 7）；目录结构与安装路径不变，不包含视觉提示词技能。

| 技能 | 当前版本 | 文件数 | 入口行数 | 清单 SHA-256 |
|---|---|---:|---:|---|
| amputee-character-writing | v4.7.0 | 32 | 167 | `65f0daa11ddead9d26b7c8c4ae631fdf3b01c0f599afbed3d314134c65ce6150` |
| amputee-prose-deai | v1.3.0 | 7 | 104 | `20ba71f2b6dd6246dc7ab5d499526b928242a0ea3cffe0b3d8ddd9ebbb251a27` |
| amputee-devotee-writing | v1.2.0 | 7 | 85 | `915710a6e1b271c3ee044813d0f2f8b43f4a6bb1ed96c650eb0160681542a306` |

### 角色创作 v4.7.0（10 文件更新）
- 细化新创作取向、改稿授权与三技能协同：明确读者取向不等于场内人物动机；获准在原事件内展开时由创作方补写，物理核复查原有和新增动作的衔接。
- 核对接触、反力、器具占用、支点切换和多人场景连续性；校正混合缺失、多肢缺失及拐杖、助行器、转移板等器具的实际承重口径。
- 明确常规日常与成人向专题的加载边界；实质事实冲突按改稿授权处理，不擅自改动锁定事实或核心事件。

### 去 AI 化 v1.3.0（7 文件更新）
- 区分读者兴趣、人物视角和叙事意图；保留有意重复、具体身体事实、动作顺序、支点、衣物与器具状态，减少机械播报和空泛套话。
- 区分开放改稿、仅润色、局部顺句与强保真；对已核实的授权展开稿进行表达修整，不压回概述，不额外添加动作和心理。
- 完善文风指纹、题材语域、对话视角和事实锁，纠错与表达分工明确；遇实质互斥或无权修正的事实冲突停手确认。

### 慕残取向创作 v1.2.0（7 文件更新）
- 明确成年读者取向与故事中是否有相关人物、感情线是独立判断，避免把读者兴趣擅自变成人物心理。
- 只有明确要求增强读者吸引力且未限制范围时，才在原有事件内部深入展开，保持起因、行动、结果、视角、人物关系和既定事实；仅润色或禁止扩写时严格限制范围。
- 加强独立运行时的物件占用、支点、位置、穿戴及视角连续性检查；完善关系边界、时代语域、合意与安全约束。

本次运行 Kimi 三套结构验收脚本：角色创作 32 文件、319 条事实 / 172 组证伪、114 题清单；去 AI 化 7 文件、53 题清单；慕残取向创作 7 文件、35 题清单。全部通过。逐文件 SHA-256 与源目录一致；本轮发布未另行执行完整模型行为实测。

</details>

<details>
<summary>2026-12-25 三件套更新说明（历史）</summary>

### 2026-12-25 更新说明（历史）

本次从 Kimi 工作区同步三套写作技能，共 46 个 Markdown 文件，其中 37 个文件有更新。不包含视觉提示词技能。三套目录及安装路径保持不变。

| 技能 | 当时版本 | 文件数 | 入口行数 | 清单 SHA-256 |
|---|---|---:|---:|---|
| amputee-character-writing | v4.6.0 | 32 | 151 | `0c8ce0f4aacaf71d690480b6b25a3483fc14e50f92ae05a34948b4cf816f3f69` |
| amputee-prose-deai | v1.2.0 | 7 | 81 | `96c07e39ca0ac228acfefac32c6722d1847aa9c5803e3c1a54796c6420d93482` |
| amputee-devotee-writing | v1.1.0 | 7 | 64 | `22236af0cfea8a44f20532dd0a1bcae27c3561d885a8d84a95b621150af3da06` |

### 角色创作 v4.6.0（23 文件更新）
- 强化全新创作取向确认、同故事续写豁免、行动选择中立与幕后核查；不把单腿移动默认等同于原地防守。
- 细化战斗逐场逐击的目标、信息差、接触、位移和支点转换核对，同时覆盖主动进退、追逐、闪避及不同器具的实际传力。
- 校准非性更衣与亲密场景的加载分界、异平面组合、先天缺如措辞与器具事实；开放改稿先修正物理错处，强保真或核心事件冲突则停手确认。

### 去 AI 化 v1.2.0（7 文件更新）
- 对齐全新创作取向确认、同故事与异作品样文的区分、按需加载与幕后交付。
- 明确开放改稿与 L1 联动同轮纠错，以及严格事实锁、限定机械改写和实质冲突停手边界；保留禁止扩写的精简润色。
- 细化文风指纹、事实锁、诊断、对话与表达零越权规则，强化合规边界。

### 慕残取向创作 v1.1.0（7 文件更新）
- 对齐独立技能触发、开放改稿协同与事实锁冲突边界，保持成年人虚构创作限定。
- 细化不同人物的关系反应、时代语域、感官与器具构型、穿脱连续性及防模板腔；强化主体性、合意和安全边界。

本次源目录结构检查通过：角色创作 32 文件、319 条事实 / 172 组证伪、114 题清单；去 AI 化 7 文件、48 题清单；慕残创作 7 文件、28 题清单。清单校验不等同于逐题模型实测。

</details>

<details>
<summary>上次角色创作 v4.5.0 更新说明</summary>

### `amputee-character-writing` v4.5.0 更新说明

- **服装几何拓扑与无分裆裙装物理校准（`references/clothing.md`）**：
  - 明确常规裙装、袍装等无分裆下装只有共用下摆而无独立空裤腿，直立与撑拐移动时缺失侧布料自然垂落或摆动，物理上不要求将该侧下摆单独折起或固定至胯部（强行单侧上提固定会斜向牵拉连续裙片并改变包覆范围），并补充下摆或空裤腿落入拐头接地处被压住牵拉的力学因果。
  - 统一长裤穿脱逐段核对沿途各裤段与开口（同步修订 `references/hip-disarticulation-single.md`、`references/hip-disarticulation-bilateral.md`），补齐小腿接受腔不经过裤脚、高位大腿/围骨盆接受腔与内裤的内外层次及脱卸约束（对齐文末拓扑穿帮快检）。
  - 修正常规肌电假肢表面电极与电池外侧衣袖耦合的硬件位置与因果错位（明确常规表面电极嵌于刚性接受腔内壁），补齐闭合对侧腋环跨肩背带穿在贴身层外、外套内的脱卸拓扑约束；修正单侧肩离断“外套仅纳肩胸件”的以偏概全，以及双侧上臂截肢对向夹持布料的胸廓间距/残肢长度几何前提并补入单侧残肢与胸壁夹持。
  - 区分外露机械膝/膝锁间隙与腔内悬吊锁销/腔外解锁按钮，补入衣物边缘卷入负压密封区致漏气与隔断电极（同步修订 `references/devices/residual-limb-socks-and-liners.md`）；修正拐杖袖口与腋下垫位置错配并补齐厚衣袖对肘拐前臂套容纳与脱出的影响（同步修订 `references/devices/elbow-crutches.md`、`references/devices/axillary-crutches.md`）；补充轮椅宽松衣摆卷入/误触摇杆、无后跟拖鞋易滑脱与无分趾脚壳不适配夹趾人字拖，统一“完整不透明衣物/直接触碰或直接揩拭内部皮肤”口径。
- **跨文件“单独出现/异平面双侧缺失”口径统一与盲审闭环**：全面补齐 `references/clothing.md`、`references/adult-writing.md`、`references/combat.md`、`references/device-loss.md` 中单/双侧条目的“单独出现时”限定及异平面双侧缺失（如一侧髋离断或膝上加另一侧膝下）逐侧合并规则；同步修正 `references/extended-planes.md`（力臂与腔壁作用力口径）、`references/quadruple-limb.md` 与 `references/triple-limb.md` 三处措辞精度。共更新 12 份引用文件，文件总数（32 份）、`SKILL.md`（151 行）、15 份类型文件（319 条事实、172 组证伪）与 9 份器具文件均保持完整不变。

</details>

## 核心定位与原则

三套技能均采用纯 Markdown，不依赖第三方库。结构与镜像校验使用 Python 标准库。

### `amputee-character-writing`（L1 物理事实核）

只处理与肢体缺失相关的解剖、生理、受力、穿脱、器具和世界设定（全新创作动笔前仅按初期取向确认条款做中性分流）。缺脚趾、半足截肢（前足／中足）见主体技能 [references/extended-planes.md](./amputee-character-writing/references/extended-planes.md) →「部分足缺失」。

1. **按实际条件判断**　身体结构允许、本人会操作、当下成功分别判断。接触、穿戴、持有、承重与控制可能同时发生，只有要求互斥时才构成冲突。
2. **保留信息差**　人物能看到或感知的内容可能有限。省略中间步骤、猜测、误判、隐瞒或转述本身不构成物理矛盾。
3. **尊重世界设定**　显式设定只改写声明范围，兼容硬规则、软规则、无代价能力和完全恢复。未改写处沿用物理基线。
4. **保持创作自由**　文风、视角、人物关系、行动选择、尺度与结局依照委托。核查留在幕后，术语可按语境转译，正文无需讲解力学过程。

### `amputee-prose-deai`（表达层去 AI 化与文风校准）

只处理表达层自然度与文风对齐，不介入 L1 物理裁定，不预设单一文风。

1. **硬事实绝对只读**　平面、留存部位、先天/后天属性、左右侧别、接触与受力、穿戴层次、器具停放、排除项、信息差与设定边界全部锁定，绝不为修辞或去重复而虚化或篡改。
2. **先锚风格，再清惯性**　有前文或样文时抽取六维文风指纹并建免杀白名单，无前文时按题材与委托初始化基线；保留古风、武侠、抒情、口语吐槽、专业术语视角与委托明示的慕残视角聚焦。
3. **区分润色与熔断**　遇纯物理审校、变体比较、仅改物理错处或严格机械保真委托时不执行表达润色；开放改稿可联动物理核同轮修正，实质前提冲突时停手交回 `amputee-character-writing` / 委托人处理。
4. **表达层零越权**　润色与顺句不增删桥段、不改变行动结果或人物关系；获准展开由创作方在原事件内完成，表达方保留核实后的细节。非诊断委托直接交付正文，不输出评课、说明或修改理由。

### `amputee-devotee-writing`（慕残取向专精创作指导）

只处理明确面向成年慕残读者或明确包含相应人物取向的虚构文学创作；没有相关人物或感情线也可以成立。

1. **显式触发与零串味**　仅在委托明确含慕残取向、承接既定慕残前文或经初期取向确认选定后加载；普通截肢题材与常规非慕残情感戏严禁扩散慕残凝视。
2. **合规红线与物理零越权**　限定成年人虚构叙事，严格区分慕残吸引与致残/自残诱导及非合意侵害；所有解剖、遮挡、穿脱与生理边界完全服从 `amputee-character-writing`。
3. **承认真实吸引与双主体立体**　拒绝圣洁化漂白、怜悯替代吸引与道德说教；慕残方打破“非魔即圣”与单一创伤归因，截肢方保持独立主体性与真实回应。
4. **改稿范围**　明确要求增强读者吸引力且未限制范围时，可在原事件内展开，保留起因、视角、核心行动、人物关系和结果。只润色或禁止扩写时不增写动作及心理。
5. **语域自洽与防新型模板腔**　古风、武侠、民国与架空彻底消化现代亚文化术语，先天肢体缺如禁用后天创伤词，警惕复刻固定油腻微动作套话。

## 仓库目录结构（共 46 个技能文件）

```text
.
├── README.md                                            # 仓库说明、安装指引与版本记录
├── AGENTS.md                                            # 仓库与工作区维护规范及验收流程
├── .gitattributes
├── .gitignore
├── amputee-character-writing/                           # 技能 1：L1 物理事实核（共 32 个 Markdown 文件）
│   ├── SKILL.md                                         # 主入口（定位与取向分流、事实基线、设定自洽、映射与幕后核查，167 行）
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
│   ├── SKILL.md                                         # 主入口（职责边界、裁决优先级、工作模式、映射与幕后复核，102 行）
│   └── references/
│       ├── amputee-ai-artifacts.md                      # 截肢小说 6 类专属 AI 病灶与转译指南（含慕残反误杀兼容）
│       ├── structural-and-lexical-deai.md               # 通用结构、词法去 AI 化与防矫枉过正
│       ├── dialogue-and-pov.md                          # 对话、视角与叙述腔调校准
│       ├── style-extraction.md                          # 六维文风指纹提取与前文对齐协议
│       ├── genre-style-boundaries.md                    # 六大常见题材分界与特殊视角/人设豁免（含慕残独立条目）
│       └── fact-lock-protocol.md                        # 事实锁解析、显性/幕后分层与物理初稿协同润色协议
└── amputee-devotee-writing/                             # 技能 3：慕残取向专精创作指导（共 7 个 Markdown 文件）
    ├── SKILL.md                                         # 主入口（职责边界与合规红线、跨技能优先级、工作模式、映射与复核，91 行）
    └── references/
        ├── attraction-and-psychology.md                 # 慕残方心理光谱与吸引源建模
        ├── amputee-subjectivity-and-dynamics.md         # 截肢方主体性与双方关系光谱
        ├── sensory-focus-and-gaze.md                    # 读者审美与人物视角、感官落点、线索猜想与使用痕迹
        ├── dark-tension-and-boundaries.md               # 暗黑张力、执念与委托边界
        ├── genre-tone-and-scale.md                      # 多题材语域、时代转译与尺度适配
        └── devotee-ai-artifacts.md                      # 慕残题材 6 类专属 AI 病灶与纠偏指南
```

- **`amputee-character-writing`**：**15 个类型文件**统一采用 4 栏结构（共 **337 条**事实条目、**179 组**证伪条目）；**9 个器具文件**统一采用 4 要素结构（`canes-and-walkers.md` 含手杖与助行器两套）。
- **`amputee-prose-deai`**：**6 份引用文件**按各自分工统一采用 4 栏结构，与物理核和慕残取向技能保持零冲突。
- **`amputee-devotee-writing`**：**6 份引用文件**统一采用 4 栏结构，完整覆盖合意亲密与暗黑张力全光谱，严守 L1 物理基线与委托边界。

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
| `main` | 稳定主线发布分支 | `amputee-character-writing`（v4.7.1） + `amputee-prose-deai`（v1.3.1） + `amputee-devotee-writing`（v1.2.1） |
| `preview` | 预发布验证分支 | `amputee-character-writing`（v4.7.1） + `amputee-prose-deai`（v1.3.1） + `amputee-devotee-writing`（v1.2.1） |
| `develop` | 日常开发与集成主线 | `amputee-character-writing`（v4.7.1） + `amputee-prose-deai`（v1.3.1） + `amputee-devotee-writing`（v1.2.1） |

### 版本演进（`amputee-devotee-writing`）

- **`amputee-devotee-writing-v1.2.1`**（2026-12-30 · 7 文件版，更新 7 份）
  - 入口 91 行，清单 SHA-256 `d3811bee45e1b430a98b423186396d66d6464ad39b98b181751e32dba0872e51`。详见最新更新说明。
  - [查看与 v1.2.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-devotee-writing-v1.2.0...amputee-devotee-writing-v1.2.1)

- **`amputee-devotee-writing-v1.2.0`**（2026-12-26 · 7 文件版，更新 7 份）
  - 入口 85 行，清单 SHA-256 `915710a6e1b271c3ee044813d0f2f8b43f4a6bb1ed96c650eb0160681542a306`。详见最新更新说明。
  - [查看与 v1.1.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-devotee-writing-v1.1.0...amputee-devotee-writing-v1.2.0)

- **`amputee-devotee-writing-v1.1.0`**（2026-12-25 · 7 文件版，更新 7 份）
  - 入口 64 行，清单 SHA-256 `22236af0cfea8a44f20532dd0a1bcae27c3561d885a8d84a95b621150af3da06`。详见最新更新说明。
  - [查看与 v1.0.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-devotee-writing-v1.0.0...amputee-devotee-writing-v1.1.0)

- **`amputee-devotee-writing-v1.0.0`**（首次正式发布 · 7 文件版）
  - 入口 64 行映射 6 份引用（清单 SHA-256 `86c785630d6a585412b3b37fbc9cad3509032a4dcef9131595d49451fb029e1f`）。
  - 完整覆盖慕残心理光谱、截肢方主体性、物理真实感官落点、暗黑张力与合规红线、多题材语域与先天缺如称谓、6 类专属 AI 病灶纠偏，完成两轮高阶模型盲审清零与 `flash` 25 题 A/C 隔离对照及三技能并载端到端实测。

### 版本演进（`amputee-prose-deai`）

- **`amputee-prose-deai-v1.3.1`**（2026-12-30 · 7 文件版，更新 7 份）
  - 入口 102 行，清单 SHA-256 `ed441f0fe7dff91f1bc7b2e0674bf0a69a1b06bcf412df7d91014bae4c131a3a`。详见最新更新说明。
  - [查看与 v1.3.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-prose-deai-v1.3.0...amputee-prose-deai-v1.3.1)

- **`amputee-prose-deai-v1.3.0`**（2026-12-26 · 7 文件版，更新 7 份）
  - 入口 104 行，清单 SHA-256 `20ba71f2b6dd6246dc7ab5d499526b928242a0ea3cffe0b3d8ddd9ebbb251a27`。详见最新更新说明。
  - [查看与 v1.2.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-prose-deai-v1.2.0...amputee-prose-deai-v1.3.0)

- **`amputee-prose-deai-v1.2.0`**（2026-12-25 · 7 文件版，更新 7 份）
  - 入口 81 行，清单 SHA-256 `96c07e39ca0ac228acfefac32c6722d1847aa9c5803e3c1a54796c6420d93482`。详见最新更新说明。
  - [查看与 v1.1.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-prose-deai-v1.1.0...amputee-prose-deai-v1.2.0)

- **`amputee-prose-deai-v1.1.0`**（慕残取向反误杀与协同兼容版 · 7 文件版）
  - 入口 80 行映射 6 份引用（清单 SHA-256 `b9c3d7edd396d1d71b6fb0c9ad02a440904868043baa3dc55cbc48b1f93eb3e8`）。
  - 单列慕残取向全光谱（清水、亲密、暗黑）正当注意力聚焦反误杀并锁死防扩散至普通截肢文本，对齐圣洁漂白、怜悯说教、油腻模板腔/脸谱物化与非现代语境现代亚文化词层清除口径。
- **2026-12-23 双技能联动优化版**（首次合入发布仓库 · 7 文件版）
  - 入口 80 行映射 6 份引用（清单 SHA-256 `e953293a817cfca250da39f1f73a49c3d521f399610bf58a9d3c9e9cb79d6bb7`）。
  - 补齐事实锁“本段显性锚点 vs 幕后约束”分层、局部单句顺句消化医学档案前缀两分规则、模糊日常略写防歧义转译与实质穿帮熔断边界、双技能并载与承接物理初稿防底本词库回渗、新角色首秀必要清晰度锚点反误杀（含遮挡禁透视边界）及按需加载表收窄。
  - 历史记录：首次建立时（7 文件，入口 80 行）清单 SHA-256 为 `ce6fd1d8699765ad2253bbf622275214ae808adcbd3cf6e954f8bd57c96f1434`。

### 版本演进（`amputee-character-writing`）

- **`amputee-character-writing-v4.7.1`**（2026-12-30 · 32 文件版，更新 26 份）
  - 入口 167 行，清单 SHA-256 `d8c72b37ef1d4661275c9ff042139fab6fc79195aabf15c1f0d71c3269a20de8`。详见最新更新说明。
  - [查看与 v4.7.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.7.0...amputee-character-writing-v4.7.1)

- **`amputee-character-writing-v4.7.0`**（2026-12-26 · 32 文件版，更新 10 份）
  - 入口 167 行，清单 SHA-256 `65f0daa11ddead9d26b7c8c4ae631fdf3b01c0f599afbed3d314134c65ce6150`。详见最新更新说明。
  - [查看与 v4.6.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.6.0...amputee-character-writing-v4.7.0)

- **`amputee-character-writing-v4.6.0`**（2026-12-25 · 32 文件版，更新 23 份）
  - 入口 151 行，清单 SHA-256 `0c8ce0f4aacaf71d690480b6b25a3483fc14e50f92ae05a34948b4cf816f3f69`。详见最新更新说明。
  - [查看与 v4.5.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.5.0...amputee-character-writing-v4.6.0)

- **[`amputee-character-writing-v4.5.0`](#amputee-character-writing-v450-更新说明)**（服装几何拓扑与无分裆裙装物理校准、肌电电极与跨肩背带及辅具衣物耦合修正、全库异平面双侧与“单独出现”限定统一）
  - 保留 32 份技能文件及原有安装路径，更新 12 份引用文件（`SKILL.md` 维持 151 行，清单 SHA-256 `a005e2dfb733c3a478d332d5626907f07dcb68ef9305f802ca3f40465f8e5fd9`）。15 份类型文件共 319 条事实、172 组证伪。完成全库 32 文件独立盲审复查清零与 `flash` 三组隔离 105 标准题 + 6 道服装专项题实测。
  - [查看与 v4.4.0 的完整差异](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.4.0...amputee-character-writing-v4.5.0)

- **`amputee-character-writing-v4.4.0`**（初期创作取向强触发中性分流、跨技能路由衔接与成人向专题分工）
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
