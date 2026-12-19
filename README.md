# amputee-character-writing（截肢者角色创作技能库）

面向 AI 智能体与虚构创作者的**截肢者角色创作 L1 物理事实核**，覆盖现实、幻想、古装、末世、科幻、战斗、亲密成人向、多职业与多种族等全题材创作、续写、审校与改写。

- **当前版本**：`amputee-character-writing-v4.0.0`（32 文件正式版 · L1 物理事实核纯化版）
- **仓库状态**：已移除旧示范样例目录 `examples/`，按 L1 物理核纯化标准完成重构，并同步至 `main`、`preview`、`develop` 三分支
- **依赖要求**：纯 Markdown 知识库，零第三方依赖，仅使用自然语言规则与 Python 标准库做结构与镜像校验

---

## 核心定位与原则

本技能严格限定为 **L1 物理事实核**，只校验与截肢相关的身体结构、生理、受力、穿脱几何拓扑、器具机械功能与非现实设定自洽。

1. **事实基线（默认硬约束）**
   - 逐侧判断真实部位、关节和接触。缺如部位不发力；穿戴、持有、承重与控制分别判断；互斥动作不同刻占用同一部位。
   - 区分主动控制、非自主反应、幻肢主观感、被动位移与器具机械动作；幻肢感不施加外力；单纯肢体截肢不代表生殖器神经功能丧失。
   - 库内使用标准解剖术语、力学术语与设备标准编号精确标定结构与条件；正式创作时按题材、时代、视角、人物身份与文风自然选用或转译，换词不改变底层结构与受力边界。
2. **物理事实与人物所知分离**
   - 幕后已知的结构、故障和设定不自动成为人物知识；分别判断“结构允许”“本人会操作”“当下成功”。
   - 人物的猜测、误判、隐瞒或转述可与事实有差异，核查保留既有信息差。
3. **非现实设定自洽约束**
   - 超出现实物理的能力、器具、再生或种族新增部位，以设定中**显式声明**的结构或功能范围为准；兼容硬规则、软规则与无代价或完全恢复。
   - 各场景共享同一套有效规则；条件变化时只撤去已失效的作用，保留其他有效能力与已发生的持久改变；未改写处遵循物理基线。
4. **情节层零干预与核查留幕后**
   - 题材、文风、节奏、心理、关系、尺度、立场、结局、辅具取舍与动作选择沿用委托与原文；结构允许的动作不附加距离、地形、体能或停用条件。
   - 不混入通用写作课、心理/审美预设、L2/L3 安全/保养/法规祈使条款或“注释消融”补丁；事实条目与检查顺序不规定正文写法与次序，不借旁白或台词播报核查步骤。

---

## 仓库目录结构（32 个技能文件）

```text
.
├── README.md                                        # 仓库说明、安装指引与版本记录
├── AGENTS.md                                        # 仓库与工作区维护规范及验收流程
├── .gitattributes
├── .gitignore
└── amputee-character-writing/                       # 技能主目录（共 32 个 Markdown 文件）
    ├── SKILL.md                                     # 主入口（定位与零干预、事实基线、设定自洽、映射与幕后核查，95 行）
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
        ├── daily-environments.md                    # 常见环境、阶段差异与多人交互物理事实
        ├── adult-writing.md                         # 情欲与亲密场景物理、生理与状态连续性
        ├── genre-adaptation.md                      # 多题材接口、多种族部位与设定自洽约束
        ├── combat.md                                # 逐类型战斗力学与循环逻辑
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

- **15 个类型文件**统一采用 4 栏结构：`解剖与形态事实`、`功能、力学与控制边界`、`常见物理穿帮`（仅做证伪）、`组合叠加规则`。当前共 **307 条**事实条目（单文件 19–22 条）与 **165 组**证伪条目（单文件 10–14 组）。
- **9 个器具文件**统一采用 4 要素结构：`结构与机械原理`、`类型适配条件`、`穿脱、上下与状态切换`、`能力边界与物理失效因果`（`canes-and-walkers.md` 含手杖与助行器两套）。

---

## 快速安装与部署

### 1. 克隆仓库（默认 `main` 或指定版本 Tag）

```bash
git clone https://github.com/suhuicongzhi123/skills---.git
cd skills---
# 如需锁定正式发布版本，可检出对应 Tag：
git checkout amputee-character-writing-v4.0.0
```

### 2. 部署到用户级或项目级技能目录

将 `amputee-character-writing` 目录完整复制到你的智能体技能加载根目录（例如 `~/.agents/skills/` 或项目内的 `.agents/skills/`）：

**Windows (PowerShell)**：

```powershell
$target = Join-Path $env:USERPROFILE ".agents\skills\amputee-character-writing"
if (Test-Path $target) { Remove-Item -Recurse -Force $target }
New-Item -ItemType Directory -Force -Path (Split-Path $target) | Out-Null
Copy-Item -Recurse -Force ".\amputee-character-writing" $target
```

**macOS / Linux**：

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/amputee-character-writing
cp -R ./amputee-character-writing ~/.agents/skills/amputee-character-writing
```

### 3. 使用与按需加载原则

- 智能体在处理截肢者角色创作、续写、审校或改写任务时，读取 `amputee-character-writing/SKILL.md`。
- 按角色和当前动作取用相关段落：单上下肢或缺失三肢及以上先读复合文件再读对应基础文件；双侧同平面读双侧文件，异平面分别读单侧文件；表外平面结合代理文件按实际结构覆写。
- 器具仅作背景且无使用、穿脱、调整、检修、故障或展示时不加载对应器具文件；计划性脱具且无替代移动或操作需求，或本不用辅具时不加载 `references/device-loss.md`；不为排除无关类型遍读文件。

---

## 分支策略与版本记录

### 分支说明

| 分支 | 定位 | 当前对齐版本 |
|---|---|---|
| `main` | 稳定主线发布分支 | `amputee-character-writing-v4.0.0` |
| `preview` | 预发布验证分支 | `amputee-character-writing-v4.0.0` |
| `develop` | 日常开发与集成主线 | `amputee-character-writing-v4.0.0` |

### 版本演进（`amputee-character-writing`）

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
