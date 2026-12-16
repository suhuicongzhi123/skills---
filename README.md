# amputee-character-writing（截肢者角色创作技能库）

面向 AI 智能体与虚构创作者的**截肢者角色创作技能库**，覆盖现实、幻想、古装、末世、科幻、战斗、亲密成人向、多职业与多种族等全题材创作、续写、审校与改写。

- **当前版本**：`amputee-character-writing-v3.1.0`（34 文件正式版）
- **仓库状态**：新版 `amputee-character-writing` 已全面替代旧库，并同步至 `main`、`preview`、`develop` 三分支
- **依赖要求**：纯 Markdown 知识库，零第三方依赖，仅使用自然语言规则与 Python 标准库做结构与镜像校验

---

## 核心理念与三大铁律

> 先确认身体能怎样运作，再让故事按创作需求发生。真实、自由、自然必须同时成立。

1. **事实基线（默认硬约束）**
   - 仅以真实解剖存在性、力学支点、残端受力方向、并发占用、穿脱几何拓扑、器械机械原理与双端供电/硬件联锁为硬约束。
   - 严禁缺如手/脚/膝/肘暗中发力、左右侧错位、唯一手并发占用、高/低平面假肢穿脱倒置或错误归因运动来源；**不附加额外限制因素**——凡解剖与机械结构允许的动作（单腿跳、跪移、爬行、无扶手移动、带故障或疲劳状态下继续行动等），不设距离、地形、环境、安全、体能或停用限制。
2. **设定超覆层（只改显式能力边界）**
   - 涉及法术、神力、异能、法器或超常假肢时，必须写齐五项显式规则（来源与载体、作用对象与质量/受力界限、替代程度、代价与限制、范围与持续时间）。
   - 全文严格一致，严禁正文暗引未声明的第二能力，未恢复功能一律回落物理事实。
3. **情节层零干预**
   - 题材、基调、人物命运与关系、结局、情感尺度、辅具取舍及动作的距离地形与执行强度完全服从创作需求，不预设立场，不强插励志、苦难、治愈、安全守则或道德说教脚本。
   - **去 AI 痕迹与语境化表达**：物理校验留在幕后、叙事展示做减法；全库清除生硬骨骼解剖腔，按题材语境动态选用日常身体部位词；强约束反照抄，参考示例只证底层力学，绝不照搬道具与桥段。

---

## 仓库目录结构（34 个技能文件）

```text
.
├── README.md                                        # 仓库说明、安装指引与版本记录
├── AGENTS.md                                        # 仓库与工作区维护规范及验收流程
├── .gitignore
└── amputee-character-writing/                       # 技能主目录（共 34 个 Markdown 文件）
    ├── SKILL.md                                     # 主入口（核心铁律、按需映射、去 AI 标准、流程与自检）
    ├── references/
    │   ├── hip-disarticulation-single.md            # 单侧齐大腿根截肢（髋离断）
    │   ├── hip-disarticulation-bilateral.md         # 双侧齐大腿根截肢（髋离断）
    │   ├── transfemoral-single.md                   # 单侧大腿截肢（膝上）
    │   ├── transfemoral-bilateral.md                # 双侧大腿截肢（膝上）
    │   ├── transtibial-single.md                    # 单侧小腿截肢（膝下，可选补充）
    │   ├── transtibial-bilateral.md                 # 双侧小腿截肢（膝下，可选补充）
    │   ├── shoulder-disarticulation-single.md       # 单侧齐肩膀头截肢（肩离断）
    │   ├── shoulder-disarticulation-bilateral.md    # 双侧齐肩膀头截肢（肩离断）
    │   ├── transhumeral-single.md                   # 单侧上臂截肢（肘上）
    │   ├── transhumeral-bilateral.md                # 双侧上臂截肢（肘上）
    │   ├── transradial-single.md                    # 单侧前臂截肢（肘下，可选补充）
    │   ├── transradial-bilateral.md                 # 双侧前臂截肢（肘下，可选补充）
    │   ├── single-upper-single-lower.md             # 单侧上肢＋单侧下肢（同侧/异侧）
    │   ├── triple-limb.md                           # 三肢截肢（A 类单手 / B 类单腿）
    │   ├── quadruple-limb.md                        # 四肢截肢（含高低平面混合规则）
    │   ├── extended-planes.md                       # 8 类表外延伸截肢平面代理与覆写指南
    │   ├── device-loss.md                           # 失去辅具时的替代移动与操作矩阵
    │   ├── clothing.md                              # 着装、穿脱拓扑、空袖/空裤腿与衣料操作
    │   ├── daily-environments.md                    # 乘车/驾驶/水域/照护硬件/阶段差异/常规双人交互
    │   ├── adult-writing.md                         # 成人作品与亲密性描写写作指导
    │   ├── genre-adaptation.md                      # 多题材适配、语境化部位选词表与设定接口
    │   ├── combat.md                                # 战斗、追逐、攻防与多目标时序规则
    │   └── devices/                                 # 9 类辅具与器具专题（各含七要素）
    │       ├── elbow-crutches.md                    # 肘拐 / 前臂拐
    │       ├── axillary-crutches.md                 # 腋拐
    │       ├── upper-limb-prostheses.md             # 上肢假肢
    │       ├── lower-limb-prostheses.md             # 下肢假肢
    │       ├── manual-wheelchairs.md                # 手动轮椅
    │       ├── power-wheelchairs.md                 # 电动轮椅
    │       ├── canes-and-walkers.md                 # 手杖与助行器
    │       ├── transfer-boards.md                   # 转移板
    │       └── residual-limb-socks-and-liners.md    # 残肢袜套、内衬与接受腔耗材
    └── examples/
        ├── realistic-scene.md                       # 现实题材校准样例（仅按需加载）
        └── fantasy-scene.md                         # 非现实设定校准样例（仅按需加载）
```

---

## 快速安装与部署

### 1. 克隆仓库（默认 `main` 或指定版本 Tag）

```bash
git clone https://github.com/suhuicongzhi123/skills---.git
cd skills---
# 如需锁定正式发布版本，可检出对应 Tag：
git checkout amputee-character-writing-v3.1.0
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

- 智能体在触发截肢者角色创作、续写、审校或改写任务时，读取 `amputee-character-writing/SKILL.md`。
- 严格遵循**按角色与场景按需加载**：单名角色按平面与场景触发加载对应文件；多角色各缺一肢分别按单角色加载，不误载复合文件；不遍历预读无关文件；样例仅在明确要求校准或查看时加载。

---

## 分支策略与版本记录

### 分支说明

| 分支 | 定位 | 当前对齐版本 |
|---|---|---|
| `main` | 稳定主线发布分支 | `amputee-character-writing-v3.1.0` |
| `preview` | 预发布验证分支 | `amputee-character-writing-v3.1.0` |
| `develop` | 日常开发与集成主线 | `amputee-character-writing-v3.1.0` |

### 版本演进（`amputee-character-writing`）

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
# 1. 基础结构与文件数量校验（34 个 Markdown、SKILL.md <= 200 行、9 个器具文件）
python -c "from pathlib import Path; r=Path('amputee-character-writing'); f=list(r.rglob('*.md')); assert len(f)==34, len(f); assert len((r/'SKILL.md').read_text(encoding='utf-8').splitlines())<=200; assert len(list((r/'references/devices').glob('*.md')))==9; print('BASIC_STRUCTURE_OK',len(f))"

# 2. 与用户级部署副本的 SHA-256 哈希一致性校验
python -c "from pathlib import Path; import hashlib; a=Path('amputee-character-writing'); b=Path.home()/'.agents/skills/amputee-character-writing'; h=lambda r:{p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in r.rglob('*.md')}; x=h(a); y=h(b); assert x==y, {'only_repo':sorted(set(x)-set(y)),'only_user':sorted(set(y)-set(x)),'different':sorted(k for k in set(x)&set(y) if x[k]!=y[k])}; print('MIRROR_MATCH',len(x))"
```
