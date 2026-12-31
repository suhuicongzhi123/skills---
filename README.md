# 截肢与先天肢体缺如角色的中文虚构创作技能库

五套写作技能，共 **62 份 Markdown**。写一个动作、修改一段对白或检查一场交锋时，可以单独选用对应技能。接续慕残取向长篇时，建议把五套装在同一目录下，由小说统筹按任务调用其余四套。

[安装与升级](#快速安装与部署) · [按任务选用](#按任务选用) · [本次更新](#本次更新) · [版本记录](#分支策略与版本记录) · [校验文件](#本地结构与镜像校验)

| 入口 | 适用任务 | 版本 | 文件数 |
|---|---|---|---:|
| [角色创作](./amputee-character-writing/SKILL.md) | 核对身体结构、动作、辅具、穿戴及世界设定 | [v4.8.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.8.0) | 32 |
| [小说去 AI 化](./amputee-prose-deai/SKILL.md) | 提取文风、诊断表达，在保留事实的前提下润色 | [v1.4.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.4.0) | 7 |
| [慕残取向创作](./amputee-devotee-writing/SKILL.md) | 处理明示的读者取向、指定场次或人物偏好 | [v1.3.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.3.0) | 7 |
| [冲突创作](./amputee-conflict-writing/SKILL.md) | 推演对抗、言语交锋、信息差与跨章后果 | [v1.0.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-conflict-writing-v1.0.0) | 7 |
| [慕残取向小说统筹](./amputee-devotee-novel-workflow/SKILL.md) | 开书选风、长篇接续、盲审与本地版本管理 | [v1.0.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-novel-workflow-v1.0.0) | 9 |

## 本次更新

**2026-12-31** · 冲突创作与小说统筹首次入库，共新增 16 份文件。原有三套技能的 46 份文件全部更新，其中一份专题改名，安装目录不变。

- **冲突创作**区分公开阻拦、有证据的暗中博弈和普通分歧。根据人物当时掌握的信息与实际行动判断得失，跟踪局部损失对后文的影响。
- **小说统筹**支持同场试写选风、接手已有作品、中断后恢复、逐章盲审和版本管理。试写、在办稿和正式稿分开处理，选定文风不自动采用样稿中的情节。
- **角色创作**区分身体结构、当时可用的支点与人物误判，细化撑拐移动、器具承重、衣物穿脱及多肢缺失的核对条件。[亲密场景物理专题](./amputee-character-writing/references/intimacy-physics.md)已改名。
- **小说去 AI 化**区分表达诊断、局部顺句与开放改稿。润色时保留指定原话、对白归属、动作次序与信息揭示时点。
- **慕残取向创作**分开处理全作受众、指定场次和人物个人偏好。仅指定一场或一人时，其他场次与视角沿用原设定。

## 快速安装与部署

```bash
git clone --branch main --single-branch https://github.com/suhuicongzhi123/skills---.git
cd skills---
```

将所需技能的整个目录放在用户级 `~/.agents/skills/` 或项目级 `.agents/skills/` 下。以冲突创作为例，安装后应能看到 `amputee-conflict-writing/SKILL.md` 和同级的 `references/`。仓库根目录的 README 和维护说明无需安装。

**从旧版升级**时先比较并备份本地改动。下列命令在仓库根目录执行，会覆盖用户级目录中的同名文件。升级角色创作时，确认新专题与入口已经复制，并核实旧文件没有独立修改后，再移除旧版的 `amputee-character-writing/references/adult-writing.md`。最后运行文末校验。

<details>
<summary>Windows PowerShell 安装五套技能</summary>

```powershell
$skills = @(
    "amputee-character-writing"
    "amputee-prose-deai"
    "amputee-devotee-writing"
    "amputee-conflict-writing"
    "amputee-devotee-novel-workflow"
)
foreach ($name in $skills) {
    $target = Join-Path $HOME ".agents/skills/$name"
    $parts = @("references")
    if ($name -eq "amputee-character-writing") { $parts += "references/devices" }
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Copy-Item -LiteralPath "./$name/SKILL.md" -Destination $target -Force
    foreach ($part in $parts) {
        $dest = Join-Path $target $part
        New-Item -ItemType Directory -Force -Path $dest | Out-Null
        Get-ChildItem -LiteralPath "./$name/$part" -File -Filter "*.md" |
            Copy-Item -Destination $dest -Force
    }
}
```

</details>

<details>
<summary>macOS / Linux 安装五套技能</summary>

```bash
for name in amputee-character-writing \
    amputee-prose-deai \
    amputee-devotee-writing \
    amputee-conflict-writing \
    amputee-devotee-novel-workflow
do
    target="$HOME/.agents/skills/$name"
    mkdir -p "$target/references"
    cp "$name/SKILL.md" "$target/"
    cp "$name/references/"*.md "$target/references/"
    if [ "$name" = "amputee-character-writing" ]; then
        mkdir -p "$target/references/devices"
        cp "$name/references/devices/"*.md "$target/references/devices/"
    fi
done
```

</details>

## 按任务选用

| 你要处理的内容 | 从哪里开始 |
|---|---|
| 核对动作是否成立 | 从[角色入口](./amputee-character-writing/SKILL.md)确定侧别、保留的肢段和器具状态，再选读[日常操作](./amputee-character-writing/references/daily-environments.md)、[衣物穿脱](./amputee-character-writing/references/clothing.md)或[战斗](./amputee-character-writing/references/combat.md)。 |
| 让续写保留原文口吻 | 对照[文风提取](./amputee-prose-deai/references/style-extraction.md)和[对白与视角](./amputee-prose-deai/references/dialogue-and-pov.md)。只改表达时，用[事实锁](./amputee-prose-deai/references/fact-lock-protocol.md)保护不能变动的细节。 |
| 只在指定场次体现慕残取向 | 按[人物关系](./amputee-devotee-writing/references/amputee-subjectivity-and-dynamics.md)和[感官与视角](./amputee-devotee-writing/references/sensory-focus-and-gaze.md)处理该场，不从读者兴趣推断人物动机。 |
| 判断一场争执谁占了上风 | 核实[双方所知](./amputee-conflict-writing/references/tactics-and-information.md)，分开看[言语交锋](./amputee-conflict-writing/references/verbal-and-social-conflict.md)和[实际得失](./amputee-conflict-writing/references/setbacks-and-consequences.md)。仅要求对白时保留纯对白格式。 |
| 接续一部慕残取向小说 | 先确认[作品与稿件](./amputee-devotee-novel-workflow/references/project.md)，再按[上下文恢复](./amputee-devotee-novel-workflow/references/context.md)、[章节接续](./amputee-devotee-novel-workflow/references/continuity.md)、[独立审读](./amputee-devotee-novel-workflow/references/review.md)与[版本管理](./amputee-devotee-novel-workflow/references/versions.md)处理。 |

只有新作确需先确定全作取向、方向仍未知，且作者未授权代选、也未表示无偏好或不愿选择时，才中性确认一次。同作续写沿用既有叙事。普通题材也可以使用冲突创作。单独校对或润色一段文字时，无需启动整章流程。

## 分支策略与版本记录

[main](https://github.com/suhuicongzhi123/skills---/tree/main) 发布稳定版，[preview](https://github.com/suhuicongzhi123/skills---/tree/preview) 用于预发布验证，[develop](https://github.com/suhuicongzhi123/skills---/tree/develop) 用于日常集成。本次三条分支和下列五个附注标签指向同一提交。标签按技能命名，检出任意一个本次标签都会得到这次发布的完整仓库。

| 本次标签 | 上一版 |
|---|---|
| [`amputee-character-writing-v4.8.0`](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.8.0) | [与 v4.7.1 比较](https://github.com/suhuicongzhi123/skills---/compare/amputee-character-writing-v4.7.1...amputee-character-writing-v4.8.0) |
| [`amputee-prose-deai-v1.4.0`](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.4.0) | [与 v1.3.1 比较](https://github.com/suhuicongzhi123/skills---/compare/amputee-prose-deai-v1.3.1...amputee-prose-deai-v1.4.0) |
| [`amputee-devotee-writing-v1.3.0`](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.3.0) | [与 v1.2.1 比较](https://github.com/suhuicongzhi123/skills---/compare/amputee-devotee-writing-v1.2.1...amputee-devotee-writing-v1.3.0) |
| [`amputee-conflict-writing-v1.0.0`](https://github.com/suhuicongzhi123/skills---/tree/amputee-conflict-writing-v1.0.0) | 首次在本仓库发布 |
| [`amputee-devotee-novel-workflow-v1.0.0`](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-novel-workflow-v1.0.0) | 首次在本仓库发布 |

<details>
<summary>历次发布与完整更新说明</summary>

点击日期可阅读当时的 README，版本号链接到对应的仓库快照。未单独打标的技能留空。

| 发布日期 | 角色创作 | 去 AI 化 | 慕残取向创作 |
|---|---|---|---|
| [2026-12-30](https://github.com/suhuicongzhi123/skills---/blob/5872b5e9280c27f90d585b8cc692177068a6377b/README.md) | [v4.7.1](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.7.1) | [v1.3.1](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.3.1) | [v1.2.1](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.2.1) |
| [2026-12-26](https://github.com/suhuicongzhi123/skills---/blob/812be9909ece1119348d840a49bae4bb2c82d927/README.md) | [v4.7.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.7.0) | [v1.3.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.3.0) | [v1.2.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.2.0) |
| [2026-12-25](https://github.com/suhuicongzhi123/skills---/blob/0138f188a81c9d29f1dc6496aaec0b7c7408f39c/README.md) | [v4.6.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.6.0) | [v1.2.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.2.0) | [v1.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.1.0) |
| [2026-12-24](https://github.com/suhuicongzhi123/skills---/blob/b9a2ec04a49176891e3f8f15113c1ba1f2b20999/README.md) | [v4.5.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.5.0) |  |  |
| [2026-12-24](https://github.com/suhuicongzhi123/skills---/blob/7dc57cad6e91741060a69bf2c5cf7ac5d3fe6e5b/README.md) | [v4.4.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.4.0) | [v1.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-prose-deai-v1.1.0) | [v1.0.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-devotee-writing-v1.0.0) |
| [2026-12-23](https://github.com/suhuicongzhi123/skills---/blob/c43de7cd2c7f198dc19697e1ab86734eca83b44e/README.md) | [v4.3.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.3.0) |  |  |
| [2026-12-22](https://github.com/suhuicongzhi123/skills---/blob/b9ace46a490b1070f5d18d7c2fa38c1a3982635f/README.md) | [v4.2.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.2.0) |  |  |
| [2026-12-20](https://github.com/suhuicongzhi123/skills---/blob/59f57a6ba2ca2a1bc0fec9224f5cd99f7c99ee6c/README.md) | [v4.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.1.0) |  |  |
| [2026-12-19](https://github.com/suhuicongzhi123/skills---/blob/376c5b751641eaf11663d76fedd29347cb9d04c1/README.md) | [v4.0.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v4.0.0) |  |  |
| [2026-12-17](https://github.com/suhuicongzhi123/skills---/blob/89c008f4f45905d95724fd4e02da0fb08d5d2c52/README.md) | [v3.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v3.1.0) |  |  |
| [2026-12-16](https://github.com/suhuicongzhi123/skills---/blob/76988796eda403e069c6b7a845e3d7b3917f4aa0/README.md) | [v3.0.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v3.0.0) |  |  |
| [2026-12-15](https://github.com/suhuicongzhi123/skills---/blob/cdf76c74f9108b1d2f334ef996245edd19e59d9b/README.md) | [v2.3.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v2.3.0) |  |  |
| [2026-12-15](https://github.com/suhuicongzhi123/skills---/blob/4887429d25fd5d73ed0fc23003d8c266ff780f83/README.md) | [v2.2.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v2.2.0) |  |  |
| [2026-12-15](https://github.com/suhuicongzhi123/skills---/blob/2a93dc07119ccaea716ac1253cc8bd9a32857468/README.md) | [v2.1.0](https://github.com/suhuicongzhi123/skills---/tree/amputee-character-writing-v2.1.0) |  |  |

</details>

## 本地结构与镜像校验

五套技能共 5 个入口、57 份引用。角色创作包含 15 份类型文件、9 份器具文件、7 份通用与专题文件。去 AI 化、慕残取向创作和冲突创作各有 6 份引用，小说统筹有 8 份。每套的完整文件映射见对应入口。

| 技能目录 | 文件数 | 入口行数 | 清单 SHA-256 |
|---|---:|---:|---|
| amputee-character-writing | 32 | 169 | 8f2c236b69355308bc974c989ea713801f060d4689e15760bd4fcb63fe3f25ff |
| amputee-prose-deai | 7 | 102 | c77a06077e0f494190758b9bb09ca03be50e5ff0455df78ccacdc80641c0947b |
| amputee-devotee-writing | 7 | 91 | b40589c15e3eb333145b94c1fabcf7e60b1a6c642f4aac9ea26995356ab10461 |
| amputee-conflict-writing | 7 | 68 | 10553ee97c5959fd36d469a9e7ea16f49a0eb1eacf3502742066480bab2261b3 |
| amputee-devotee-novel-workflow | 9 | 39 | ff98d181828eda9a172f615e56a586076d1cd290b49b55eb4f042a2abf0038cb |

每份清单按技能目录内的相对路径排序，路径使用正斜杠。每行依次写入文件 SHA-256、两个空格、路径和 LF，再对整份 UTF-8 清单计算 SHA-256。

<details>
<summary>用 Python 3 校验仓库与已安装副本</summary>

在仓库根目录运行以下 Python 代码。默认同时检查用户级安装。只检查仓库时将 `mirror` 设为 `None`，检查项目安装时改为该项目的技能根目录。

```python
from pathlib import Path
from hashlib import sha256
import re

mirror = Path.home() / ".agents/skills"
readme = Path("README.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| (amputee-[a-z-]+) \| (\d+) \| (\d+) \| ([0-9a-f]{64}) \|$", readme, re.M)
if len({row[0] for row in rows}) != 5:
    raise SystemExit("请核对 README 中的五份清单")

def inspect(root, count, lines):
    files = {}
    if (root / "examples").exists():
        raise SystemExit(f"请核对旧目录 {root / 'examples'}")
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        data = path.read_bytes()
        text = data.decode("utf-8")
        if text.startswith("\ufeff") or "\r" in text or not text.endswith("\n"):
            raise SystemExit(f"编码或换行异常 {path}")
        files[rel.as_posix()] = sha256(data).hexdigest()
    entry = (root / "SKILL.md").read_text(encoding="utf-8")
    if len(files) != count or len(entry.splitlines()) != lines or lines > 200:
        raise SystemExit(f"文件数或入口行数异常 {root}")
    return files

for name, count, lines, expected in rows:
    files = inspect(Path(name), int(count), int(lines))
    listing = "".join(f"{files[k]}  {k}\n" for k in sorted(files))
    if sha256(listing.encode("utf-8")).hexdigest() != expected:
        raise SystemExit(f"发布清单不匹配 {name}")
    if mirror is not None:
        installed = inspect(mirror / name, int(count), int(lines))
        diff = [k for k in files.keys() | installed.keys() if files.get(k) != installed.get(k)]
        if diff:
            raise SystemExit(f"{name} 安装差异 {sorted(diff)}")
    print("OK", name, count, expected)
```

</details>

本次发布复核了五套结构检查、用户级镜像和仓库文件。源版本验收已覆盖 62 份文件的独立审查、33 道抽测题的三组隔离对照及小说统筹流程验证。发布时按逐文件摘要确认版本一致，未重跑完整题库。维护流程见 [AGENTS.md](./AGENTS.md)。
