# amputee-character-writing · 截肢者角色创作技能库

为含截肢或先天肢体缺如角色的虚构作品提供物理一致性核查，支持创作、续写、改写与审校。现实题材和非现实设定均可使用。

**当前版本** [v4.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.1.0) · [技能入口](./amputee-character-writing/SKILL.md) · [安装与部署](#快速安装与部署) · [版本记录](#分支策略与版本记录)

## v4.1.0 更新说明

本版集中改进了小说成稿、肩髋离断、战斗和日常动作的物理一致性。沿用原有 32 份 Markdown 文件，安装路径和调用方式不变。

- **成稿与审校**　发现误写时，直接改写相关语句和后续动作，清除旁白里的自我纠错。保留人物有意的误认和改口。审校时逐句定位矛盾，避免把相邻的合理动作一并判错。
- **肩膀、胯部和肢段**　单纯肩离断侧没有上臂，但肩部仍可被触碰，通常也能耸肩。单纯髋离断侧没有大腿，但保留骨盆，髋部体表仍可贴靠或受压。若同时切除其他结构，按实际范围另判。
- **交手与闪避**　分开核对对手能辨认的目标、出手方向、运动轨迹与实际接触。缺肢本身不会自动形成诱饵、优先目标或反击机会。保留故事中已有依据的佯动与误判。
- **日常操作与起居**　新增 17 条判断依据，涵盖单手取物、书写、旋拧、擦洗、按键与触屏、拉链与衣袋、端杯、坐轮椅时开门与转向、床面转移和翻身等。按动作取用，不预设辅具或他人协助。
- **感觉、动作与器具**　区分幻肢感、真实肌肉收缩和假肢传回的振动。细化假手开合、假膝阻尼、悬吊、轮锁与滑移、肌电采集等条件。多人和复合缺失逐人逐侧核对。
- **状态连续性**　分别追踪身体部位、器具、衣物和设定的有效范围。临时能力结束后，永久改变和其他仍有效的能力继续保留。

维护对照题扩展到 80 道，其中 23 道覆盖新增的日常场景和器具条件。题目与测试记录留在维护工作区，不随技能加载。较弱模型在三肢组合、充电联锁和限定改写中仍有误判。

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
    ├── SKILL.md                                     # 主入口（定位与零干预、事实基线、设定自洽、映射与幕后核查，138 行）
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
git clone --branch amputee-character-writing-v4.1.0 --single-branch https://github.com/suhuicongzhi123/skills---.git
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
| `main` | 稳定主线发布分支 | `amputee-character-writing-v4.1.0` |
| `preview` | 预发布验证分支 | `amputee-character-writing-v4.1.0` |
| `develop` | 日常开发与集成主线 | `amputee-character-writing-v4.1.0` |

### 版本演进（`amputee-character-writing`）

- **[`amputee-character-writing-v4.1.0`](#v410-更新说明)**（成稿纠错、肩髋离断、战斗与日常操作）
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
