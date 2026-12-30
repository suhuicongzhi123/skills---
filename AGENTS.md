# 仓库与工作区维护说明：截肢者虚构创作三件套技能库

## 1. 维护对象与主副本

本仓库维护并同步发布三套独立技能：`amputee-character-writing`（L1 物理事实核，32 份交付文件）、`amputee-prose-deai`（表达层去 AI 化与文风校准，7 份交付文件）与 `amputee-devotee-writing`（慕残取向专精创作指导，7 份交付文件），合计 **46 个 Markdown 文件**（不含视觉提示词技能）。默认维护顺序为：

1. 在工作区主副本或本仓库副本中阅读、修改和测试（验收前只改工作区）。
2. 验收通过后同步到用户级技能目录与发布仓库。
3. 同步后比较全部 Markdown 文件集合与逐文件 SHA-256 哈希（含检查并清理多出的旧文件或空目录）。

| 技能 | 发布仓库副本 | 跨对话维护主副本 | 用户级部署副本 | 交付份数 |
|---|---|---|---|---|
| `amputee-character-writing` | `amputee-character-writing/` | `.agents/skills/amputee-character-writing/` | `~/.agents/skills/amputee-character-writing/`（Windows：`%USERPROFILE%\.agents\skills\amputee-character-writing\`） | 入口及 31 份引用，共 32 份 |
| `amputee-prose-deai` | `amputee-prose-deai/` | `.agents/skills/amputee-prose-deai/` | `~/.agents/skills/amputee-prose-deai/`（Windows：`%USERPROFILE%\.agents\skills\amputee-prose-deai\`） | 入口及 6 份引用，共 7 份 |
| `amputee-devotee-writing` | `amputee-devotee-writing/` | `.agents/skills/amputee-devotee-writing/` | `~/.agents/skills/amputee-devotee-writing/`（Windows：`%USERPROFILE%\.agents\skills\amputee-devotee-writing\`） | 入口及 6 份引用，共 7 份 |

发布仓库、工作区镜像与用户级副本只同步各技能目录内登记的 `SKILL.md` 与 `references/` 中的 Markdown 文件。`.codeartsdoer/`、`.security/`、编辑器索引、缓存和版本控制元数据不属于技能交付物，不复制、不纳入哈希集合。维护脚本、验收清单、历史摘要与独立项目稿件放在技能目录外，不随技能发布。

若多侧同时发生变化，先按相对路径比较内容并人工合并；不得仅凭时间戳盲目覆盖。新增或删除文件时，各侧都要检查文件集合，而不只检查同名文件内容。

## 2. 持续适用的隔离约束

维护、测试和审查上述技能时，不得读取、加载、搜索或参考 `novel-amputee-writing` 与 `video-amputee-prompt` 的正文、结构、示例、描述或缓存。技能列表中的摘要也不可作为信息来源。三套技能各自独立维护，内容修改只依据当前任务、目标技能、通用解剖与物理常识、中文写作表达规律及原创能力完成（仅在对齐跨技能接口与冲突边界时可核对关联技能入口声明，严禁复制正文或破坏独立运行）。

隔离测试代理也必须收到同一禁令，按组限定到目标技能的一个副本（无技能组不读任何文件）。

## 3. 当前结构与固定约束

本仓库共包含 **46 个 Markdown 交付文件**（`amputee-character-writing` 32 份 + `amputee-prose-deai` 7 份 + `amputee-devotee-writing` 7 份）。

### 3.1 `amputee-character-writing`（32 个 Markdown 文件）

1 个主文件、11 个固定类型文件、4 个已登记低平面可选类型文件、9 个器具文件、7 个通用与专题文件。不保留示范样例目录 `examples/`。

```text
amputee-character-writing/
├── SKILL.md
└── references/
    ├── 11 个固定类型文件
    ├── 4 个低平面可选类型文件    # transtibial/transradial single & bilateral
    ├── devices/                 # 9 个器具文件
    ├── adult-writing.md         # 情欲与亲密场景物理、生理与状态连续性
    ├── clothing.md              # 服装几何拓扑与辅具耦合
    ├── combat.md                # 战斗目标、轨迹、接触与逐类型力学
    ├── daily-environments.md    # 常见环境、日常操作、起居及多人协作
    ├── device-loss.md           # 失去辅具时的结构替代矩阵
    ├── extended-planes.md       # 表外延伸截肢平面代理与差异指南
    └── genre-adaptation.md      # 多题材接口、多种族部位与设定自洽约束
```

11 个类型文件名固定，不得增删或改名：

- `hip-disarticulation-single.md`
- `hip-disarticulation-bilateral.md`
- `transfemoral-single.md`
- `transfemoral-bilateral.md`
- `shoulder-disarticulation-single.md`
- `shoulder-disarticulation-bilateral.md`
- `transhumeral-single.md`
- `transhumeral-bilateral.md`
- `single-upper-single-lower.md`
- `triple-limb.md`
- `quadruple-limb.md`

已登记的 7 个可选补充文件（同步维护与校验）：

- `references/transtibial-single.md`（单侧小腿截肢／膝下）
- `references/transtibial-bilateral.md`（双侧小腿截肢／膝下）
- `references/transradial-single.md`（单侧前臂截肢／肘下）
- `references/transradial-bilateral.md`（双侧前臂截肢／肘下）
- `references/daily-environments.md`（常见环境、日常操作、起居及多人协作）
- `references/extended-planes.md`（表外延伸截肢平面代理与差异指南）
- `references/adult-writing.md`（情欲与亲密场景物理、生理与状态连续性）

后续若按需要增删已登记文件，须同步更新 `SKILL.md` 映射表、各侧副本及本文件计数。

### 3.2 `amputee-prose-deai`（7 个 Markdown 文件）

1 个主文件、6 份已登记引用文件。不保留额外子目录或样例目录。

```text
amputee-prose-deai/
├── SKILL.md
└── references/
    ├── amputee-ai-artifacts.md         # 截肢小说 6 类专属 AI 病灶与转译指南
    ├── structural-and-lexical-deai.md  # 通用结构、词法去 AI 化与防矫枉过正
    ├── dialogue-and-pov.md             # 对话、视角与叙述腔调校准
    ├── style-extraction.md             # 六维文风指纹提取与前文对齐协议
    ├── genre-style-boundaries.md       # 多题材文风适配与反误杀边界
    └── fact-lock-protocol.md           # 事实锁与物理初稿协同润色协议
```

### 3.3 `amputee-devotee-writing`（7 个 Markdown 文件）

1 个主文件、6 份已登记引用文件。不保留额外子目录或样例目录。

```text
amputee-devotee-writing/
├── SKILL.md
└── references/
    ├── attraction-and-psychology.md         # 慕残方心理光谱与吸引源建模
    ├── amputee-subjectivity-and-dynamics.md # 截肢方主体性与双方关系光谱
    ├── sensory-focus-and-gaze.md            # 视线调度、感官聚焦与物理真实落点
    ├── dark-tension-and-boundaries.md       # 暗黑张力、执念与边界博弈
    ├── genre-tone-and-scale.md              # 多题材语域、时代转译与尺度适配
    └── devotee-ai-artifacts.md              # 慕残题材 6 类专属 AI 病灶与纠偏指南
```

增删任一技能文件时，须同步更新对应 `SKILL.md` 映射表、检查脚本清单、各侧副本及本文件计数。

## 4. 内容与编辑规则

2026-12-30 三技能协同边界：读者取向与人物动机独立，不据读者取向推断人物关系或增加观察者。明确要求增强读者吸引力且未另限范围时，由创作方在原事件内展开，保留起因、核心行动、结果、人物关系及视角，物理方核对新增部分与原事实，表达方保留核实后的展开。只润色、禁止扩写、强保真及纯审校按原授权范围处理；事实互斥、错误动作锁定或核心事件无法成立时停止并确认。涉及显性对抗、有据隐性博弈或言语与得失交锋的创作、续写与获准实质改稿，三套技能均可按需在幕后协同 `amputee-conflict-writing`（该技能不在本仓库发布范围内）；纯审校、变体比较、只改物理错处与强保真任务不触发冲突推演。


### 4.1 `amputee-character-writing`（L1 物理核纯化标准）

- **编码与路径**：全部文件使用 UTF-8（无 BOM）与 LF 换行；技能包内部跨文件引用统一使用相对技能根目录的正斜杠路径（如 `SKILL.md`、`references/extended-planes.md`、`references/devices/power-wheelchairs.md`），文件名大小写与磁盘一致。
- **定位与绝对中立**：本技能严格限定为 **L1 物理事实核**，仅保留解剖存在性、生理事实、生物力学、并发占用、几何穿脱拓扑、机械原理、硬件联锁与非现实设定自洽约束。严禁混入：
  - 通用写作课（禁用词表、修辞禁令、人设口癖怪癖、场景卡结构、视角或弧光限制、台词盲测、对照故事样例）。
  - 心理画像预设、身材审美预设、情绪到微动作模板、审美推销文案或社会礼仪议题。
  - L2/L3 安全守则、卫生保养祈使、康复医嘱、交规/民航/施工法规或距离、地形、环境、体能、停用等额外限制。凡“角色做得到但会引发压痛、损伤、失稳、磨损、损坏或违法”的事项，一律改写为纯因果陈述（“若发生 X，则产生 Y 结果”），不得用祈使禁令禁止。
  - **禁止注释消融**：不得保留具象引导、生活剧本、道具菜单、限制性建议或默认辅具锚定后再通过“仅作启发”“禁照抄”“由剧情决定”“若显式使用某器具则…”等括号或尾句做表面消融；应直接删除引导性内容本身。
  - **初期创作取向确认分流**：入口中的初期创作取向确认条款仅作中性分流，仅对未明示取向的全新创作触发（确认前不预先试写正文、不提供默认样稿、不外泄内部技能名或核查说明），不得引入心理预设或剧情引导；确认或明示含慕残取向时在幕后按需衔接 `amputee-devotee-writing`，严禁对普通截肢或常规非慕残任务加载。
- **标准解剖术语**：全库内部正文统一使用标准、中性的解剖学部位词，仅在 `SKILL.md` 与 `genre-adaptation.md` 保留按题材、时代、视角、人物身份与文风自然选用或转译的对称原则；换词不改变底层结构与受力边界。
- **`SKILL.md` 约束**：保持不超过 200 行，避免超长单行补丁；只保留定位与取向分流、事实基线、设定自洽约束、文件映射与加载边界、执行与幕后硬核查。
- **类型文件 4 栏结构**（全部 15 个类型文件）：`1. 解剖与形态事实` / `2. 功能、力学与控制边界` / `3. 常见物理穿帮` / `4. 组合叠加规则`；第 1–2 栏合计至少 12 条硬事实，第 3 栏至少 10 组仅证伪的 `错误写法 → 物理事实`。
- **器具文件 4 要素结构**（全部 9 个器具文件；`canes-and-walkers.md` 含手杖与助行器两套）：`结构与机械原理` / `类型适配条件` / `穿脱、上下与状态切换` / `能力边界与物理失效因果`。
- **加载与分工边界**：常规非慕残亲密戏只加载 `references/adult-writing.md`，不加载 `amputee-devotee-writing`；无情欲与亲密张力的非性更衣或裸露归 `references/daily-environments.md`；无情欲、亲密张力或实质亲密接触的慕残清水暗涌不加载 `references/adult-writing.md`；慕残且有情欲、亲密性张力、私密脱具显露或情欲向裸露时按实际场景协同叠加。
- **零外部依赖**：维护与验收仅使用自然语言清单、Markdown 和 Python 标准库。

### 4.2 `amputee-prose-deai`（表达层去 AI 化与文风校准标准）

- **编码与路径**：全部文件使用 UTF-8（无 BOM）与 LF 换行（末尾保留 LF）；除 `SKILL.md` 外其余引用文件首行必须为一级标题，不含 YAML 元数据。
- **定位与禁区**：只管含截肢或先天肢体缺如角色中文虚构作品的表达层去 AI 化、文风指纹提取与带事实锁润色。不介入 L1 物理裁定，不预设剧情、单一文风或人物心理，不设立死板禁词表或写作教程。
- **内部冲突裁决优先级**：以服从委托明确边界与强保真停手机制为前提（互斥时停手交回），固定为 `锁定事实与物理清晰度 > 委托原话与有意安排 > 前文文风指纹与目标题材风格 > 去 AI 化规则`。
- **强保真禁区**：纯物理审校、变体比较、只改物理错处、只改标点或时态、逐字保真或仅做指定变换且禁改其余字句等任务不执行表达润色；明确润色且禁止扩写时可正常精简润色。开放式改稿可与 L1 同轮修正物理误写；严格事实锁、互斥前提或修正将瓦解核心事件时停止润色并标注矛盾交回 `amputee-character-writing` 或委托人。独立运行时按物理核查边界说明，不启用表达润色。
- **`SKILL.md` 约束**：含元数据不超过 200 行，单行 `description`，映射全部 6 份引用文件。
- **6 份引用文件固定 4 栏结构**：与 `amputee-character-writing` 物理基线保持零冲突，并与 `amputee-devotee-writing` 在慕残视角反误杀、去漂白、去现代亚文化词层及防串味口径上保持一致。

### 4.3 `amputee-devotee-writing`（慕残取向专精创作指导标准）

- **编码与路径**：全部文件使用 UTF-8（无 BOM）与 LF 换行（末尾保留 LF）；除 `SKILL.md` 外其余引用文件首行必须为一级标题，不含 YAML 元数据。
- **定位与启用边界**：只管明确面向慕残读者或明确含慕残取向、残肢审美吸引、相关亲密互动与暗黑关系张力的虚构文学创作（可无慕残人物或爱情线）。严禁向普通截肢题材或常规非慕残情感戏扩散慕残凝视。
- **跨技能冲突裁决优先级**：固定为 `委托明确边界 > L1 物理事实与状态连续性（amputee-character-writing） > 人物心理逻辑、冲突博弈因果与慕残关系张力（涉及对抗时与 amputee-conflict-writing 同层按域协同，与前文视角纯度、既定称呼及时代语域共守） > 表达层文风与去 AI 化（amputee-prose-deai）`。不预设单一心理归因、固定结局或道德立场，不加死板禁词表或桥段菜单。
- **`SKILL.md` 约束**：含元数据不超过 200 行，单行 `description`，固定 6 节二级标题（职责与启用边界、跨技能冲突裁决优先级、工作模式与交付、核心创作基准、文件映射与按需加载、交付前幕后复核），映射全部 6 份引用文件。
- **6 份引用文件固定 4 栏结构**：
  - `references/attraction-and-psychology.md`：`1. 吸引源与聚焦维度` / `2. 自我认知与情感分寸光谱` / `3. 常见脸谱化误区与去预设原则` / `4. 物理与叙事锚定约束`
  - `references/amputee-subjectivity-and-dynamics.md`：`1. 截肢方的主体性反应光谱` / `2. 关系演化与互动格局` / `3. 合意表达与自然试探写法` / `4. 反工具化与物理协同约束`
  - `references/sensory-focus-and-gaze.md`：`1. 读者审美与人物视角` / `2. 物理真实的感官与欲望落点` / `3. 脱具、显露与接触转换的节奏层次` / `4. 严禁假触觉与防油腻模板校准`
  - `references/dark-tension-and-boundaries.md`：`1. 暗黑关系谱系与戏剧张力源` / `2. 心理压迫与反抗的立体写法` / `3. 物理边界与器具控制权的真实张力` / `4. 委托边界与防反向污染`
  - `references/genre-tone-and-scale.md`：`1. 尺度分层与节奏控制` / `2. 跨时代与多题材去现代词层转译` / `3. 多视角与人设适配` / `4. 先天缺如与后天截肢的审美称谓分界`
  - `references/devotee-ai-artifacts.md`：`1. 六类专属 AI 病灶识别机理` / `2. 纠偏改写原则与防新型模板腔` / `3. 反误杀边界与豁免条件` / `4. 与去 AI 化及物理核的协同边界`

## 5. 跨文件一致性重点

- 全新创作的未明示取向项（含异作品样文另开新篇）先中性确认，不提前写正文；同故事续写和已明确取向任务不重复询问。开放式改稿在授权范围内先按 L1 修错，再同轮完成表达及取向校准；强保真、互斥前提或核心事件冲突则停手确认。
- 战斗动作逐场逐击核对出手者所知、目标实体、实际接触、支点与位移；不默认截肢角色被动防守，也不以缺失肢段作为当然目标。非性更衣与亲密性张力按实际场景分流。

每次修改后至少核对以下边界：

- **L1 物理核基线**：单纯肩离断保留肩部无上臂，单纯髋离断保留骨盆与臀部无大腿；表外 8 类平面按 `extended-planes.md` 覆写；单腿跳、撑拐摆移、假肢悬吊/锁销/负压/对线、电动轮椅充电联锁与双电机离合释放杆独立状态、五类运动来源及单纯截肢不推生殖器神经功能丧失均前后一致。
- **去 AI 化与物理核零冲突**：事实锁“显性锚点 vs 幕后约束”分层、局部单句顺句两分处理医学档案前缀、先天缺如禁用后天创伤词、泛称拐不具体化、模糊略写消歧与实质穿帮熔断区分、防底本词库回渗与新角色首秀锚点（禁透视不透明衣物）均严密一致。
- **三技能联动一致性**：
  - `amputee-character-writing` 初期取向确认强触发条款与豁免范围清晰闭环，绝不误伤纯审校、变体比较、获准改写、承接同故事已有前文的续写及已明示取向任务；
  - `amputee-devotee-writing` 全部引用与 `amputee-character-writing` 的解剖、遮挡、穿脱拓扑、材质导热/电驱发热、停放可达性及“器具移位不等于丧失尚存肢体能力”保持零冲突，并清晰切分“未授权改物理时遇硬冲突须熔断回交”与“明确要求同步修正迎合凝视型物理失真时按 L1 同步改写”；
  - `amputee-prose-deai` 仅对委托或协同技能明确确立的慕残取向启用正当视线聚焦反误杀豁免（严防向普通截肢文本扩散），并与 `amputee-devotee-writing` 保持去漂白、去怜悯替代吸引、去新型模板腔及古风/民国/架空去现代亚文化词层的口径统一；
  - 三套技能与 `amputee-conflict-writing` 按域协同：物理核继续专责身体结构、受力、支撑、接触与器具去向，慕残技能管读者审美重心与关系张力，冲突技能管双方所知、目标筹码与实际得失；纯对白委托把局势与动作制约留在幕后，仅润色与纯诊断不增写对抗回合。

## 6. 验收流程

### 6.1 结构检查

在仓库根目录运行（若在工作区镜像中运行，将路径替换为 `.agents/skills/<技能名>`）：

```bash
python -c "from pathlib import Path; specs=[('amputee-character-writing',32,9),('amputee-prose-deai',7,None),('amputee-devotee-writing',7,None)]; [((r:=Path(n) if Path(n).exists() else Path('.agents/skills')/n),(f:=list(r.rglob('*.md'))), (_ for _ in ()).throw(AssertionError((n,len(f)))) if len(f)!=cnt else None, (_ for _ in ()).throw(AssertionError('examples')) if (r/'examples').exists() else None, (_ for _ in ()).throw(AssertionError('entry>200')) if len((r/'SKILL.md').read_text(encoding='utf-8').splitlines())>200 else None, (_ for _ in ()).throw(AssertionError('devices')) if dev is not None and len(list((r/'references/devices').glob('*.md')))!=dev else None, (_ for _ in ()).throw(AssertionError('encoding')) if any(p.read_bytes().startswith(b'\xef\xbb\xbf') or b'\r\n' in p.read_bytes() for p in f) else None) for n,cnt,dev in specs]; print('BASIC_STRUCTURE_OK', 46)"
```

### 6.2 镜像一致性检查

在仓库根目录运行（使用 `Path.home()`，不绑定特定用户名）：

```bash
python -c "from pathlib import Path; import hashlib; h=lambda r:{p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(r.rglob('*.md'), key=lambda q:q.relative_to(r).as_posix())}; m=lambda d:hashlib.sha256(('\n'.join(f'{d[k]}  {k}' for k in sorted(d))+'\n').encode('utf-8')).hexdigest(); [((a:=Path(n) if Path(n).exists() else Path('.agents/skills')/n),(b:=Path.home()/'.agents/skills'/n),(x:=h(a)),(y:=h(b)), (_ for _ in ()).throw(AssertionError((n,sorted(set(x)-set(y)),sorted(set(y)-set(x)),sorted(k for k in set(x)&set(y) if x[k]!=y[k])))) if x!=y else None, (_ for _ in ()).throw(AssertionError('examples')) if (b/'examples').exists() else None, print('MIRROR_MATCH',n,len(x),m(x))) for n in ('amputee-character-writing','amputee-prose-deai','amputee-devotee-writing')]"
```

### 6.3 独立审查与对比实测

每次实质性修改后，由独立代理沿用父代理模型盲审目标技能的全部文件（涉及跨技能接口联动变更时同步复核关联入口与维护清单口径）。协调者复核修正并复查。审查、修订、评分与复核均沿用父代理模型。

仅对照实测使用同一较弱模型与同一推理设置。同步前在独立上下文执行 A（无技能不读文件）/ B（同步前用户级旧版，首次发布无旧版时跳过）/ C（候选新版）隔离对照，逐组传达第 2 节隔离禁令，不发送核对清单、考点标题、改动说明、预期答案或其他组结果。测试与维护资料留在技能目录外。

## 7. 维护完成条件

- 三套技能共 46 份文件的结构检查、编码/换行检查、合规/反误杀边界与跨文件一致性检查全部通过。
- 独立盲审复核通过，发现的问题已在主副本修完并复查清零。
- 发布仓库副本、工作区镜像与用户级副本文件集合及逐文件 SHA-256 哈希完全一致（无孤儿文件或残留 `examples/` 目录）。
- 未把测试输出、临时日志、缓存或隐藏元数据混入技能目录。
- 文件布局、维护流程或加载规则发生变化时，已同步更新本文件及 `README.md`。
- 最终交付使用完整绝对路径；技能包内部跨文件引用统一使用相对技能根目录路径，`AGENTS.md` 等仓库说明使用相对路径。
