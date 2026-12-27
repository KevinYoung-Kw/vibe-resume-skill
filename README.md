![Vibe Resume Skill：AI 简历生成与排版](assets/cover.png)

# Vibe Resume Skill：AI 简历生成与排版

<!-- yarkr:badges:start -->
[![Indexed on Yarkr](https://api.yarkr.com/functions/v1/api/api/v1/badges/repos/KevinYoung-Kw/vibe-resume-skill/version.svg)](https://yarkr.com/arks/kevinyoung-kw/vibe-resume-skill)
<!-- yarkr:badges:end -->

**快速生成精美简历，快速更新和编排内容，把时间留给经历本身，而不是字号、间距和分页。**

[![License](https://img.shields.io/badge/License-CC%20BY--NC%204.0-555555?style=flat-square)](LICENSE)
[![HTML](https://img.shields.io/badge/Output-HTML%20%2B%20PDF-E34F26?style=flat-square)](assets/templates/basic-a4/resume.html)
[![Skill](https://img.shields.io/badge/Format-Agent%20Skill-111111?style=flat-square)](SKILL.md)

<p align="center">
  <a href="https://colaos.ai"><img src="assets/cola-logo.png" height="56" alt="Cola 支持"></a>
  &nbsp;&nbsp;
  <a href="https://workbuddy.homes/cases/submissions/vibe-resume/"><img src="assets/workbuddy-icon.svg" height="56" alt="WorkBuddy 蓝皮书"></a>
</p>
<p align="center">
  <sub>
    <a href="https://colaos.ai">Cola</a> 支持
    ·
    收录于 <a href="https://workbuddy.homes/cases/submissions/vibe-resume/">WorkBuddy 蓝皮书</a>
  </sub>
</p>


`vibe-resume-skill` 是一套给 AI 编程助手使用的简历 Skill。把你的经历、现有简历或目标岗位交给它，就能生成一份排版完整的简历；后续新增经历、替换内容或调整投递方向，也可以直接通过对话完成。

Skill 内置 12 套 A4 模板，并把一页排版、内容密度、头像、二维码和最终检查等要求写进了规则。你只需要说明想改什么，剩下的编辑与排版交给 AI。

![支持主流 Coding Agent](assets/demos/coding-agents.png)

## 适用场景

1. **从零整理一份新简历**

   经历分散在项目文档、实习总结或作品集中，还没有形成完整简历。把材料和目标岗位交给 AI，它会先整理事实，再生成一页版本。

   `根据这些材料整理一份 AI 产品简历，先确认事实，再使用 basic-a4 输出 HTML 和 PDF。`

2. **更新一份已经排好的简历**

   已经有满意的 PPT、PDF、Word 或 HTML 简历，但新增一段经历后，原来的分页、间距和对齐很容易被打乱。Skill 会尽量复用现有视觉语言，插入或替换内容，再重新平衡整页版式。

   `保留当前模板，把这段实习加入实习经历；不要删减其他内容，重新检查一页排版。`

3. **针对不同岗位维护多个版本**

   同一段经历投递不同岗位时，事实不变，但顺序、标题、关键词和篇幅侧重需要调整。把 JD 一并提供，就可以生成对应版本。

   `基于这份 JD 调整为数据产品方向，保留原始事实，并单独导出一个版本。`

4. **只打磨内容，先不排版**

   履历先堆在 `raw.data.yaml`。对着这份 JD 从 raw **复制**适合的经历，打磨成这一次的 `resume.data.yaml`，再套模板。投 B 岗用同一份 raw 再导一份，不要从 raw 里删。

   `从 raw.data.yaml 按这份 JD 导出 resume.data.yaml，先给我看选了哪些经历。`

![Vibe Resume Skill 工作原理](assets/demos/hero.png)

## 30 秒

1. 先往 [`examples/raw.data.yaml`](examples/raw.data.yaml) 里记履历；针对某个岗位再导出一份 [`examples/demo.data.yaml`](examples/demo.data.yaml) 这样的 `resume.data.yaml`。
2. 指定一套模板，例如 `swiss-neue`；不指定则默认 `basic-a4`。
3. 拿到一页 HTML/PDF。AI 必须套用官方模板，不能自己发明版式。

想先看成品：直接打开 [`examples/demo/resume.html`](examples/demo/resume.html)（这是 `basic-a4` 按 demo 数据渲染的结果）。

```text
把 examples/demo.data.yaml 套到 swiss-neue，输出一页简历。
```

AI 什么时候可以改模板：

- **换数据**：随时。复制 yaml，粘回来，只换字，不换版式。
- **换官方模板**：要「全变样」时用这个。同一份数据套另一套（12 选 1），不要自己画。
- **微调间距/字号**：内容填完、导出一看才动，而且只动现有模板。
- **发明新模板**：正常写简历时不要。那是加模板库的流程，要单独同意。

## 怎么用

第一步，把仓库地址发给你的 AI 编程助手：

```text
https://github.com/KevinYoung-Kw/vibe-resume-skill
```

第二步，让它安装 Skill：

```text
帮我安装这个 Skill，然后用它帮我写简历。
```

在 Codex 中，仓库名和技能名不同。将完整目录安装到项目的 `.agents/skills/html-resume-builder/`，确认其下直接包含 `SKILL.md`、`scripts/`、`assets/` 等。重新打开项目后可以显式调用：

```text
$html-resume-builder 请用默认模板整理我的履历，先给我核对事实，确认后导出可编辑 HTML 和单页 A4 PDF。
```

从干净的源码目录执行 `python scripts/package_skill.py`（需要 PyYAML），将 `output/html-resume-builder.zip` 解压到上述 `.agents/skills/` 即可。请勿把个人资料放进打包的资源、脚本、示例或参考目录。

<details>
<summary>本地冒烟测试（仅虚构数据）</summary>

准备 Python 3.10+、PyYAML、lxml、Node.js、Chrome/Chromium、Poppler 命令行工具及中文字体。在仓库根目录执行，输出目录需尚不存在：

```sh
python scripts/smoke.py output/test
python scripts/smoke.py output/full --all --expected-font Noto
```

第二条适合安装了 Noto CJK 的 Linux 环境。默认按模板清单检查字体。可用 `--chrome` 指定浏览器路径。脚本验证 ZIP 一致性，从解压目录创建默认模板，套用两轮固定样例并检查 PDF 文字和日期。`--all` 另测 12 份原始模板。请检查各目录的截图和 `qa.json`。测试不会调用模型，也不验证聊天宿主的自动触发。

</details>

第三步，选择模板并提供材料。你可以上传已有简历，也可以直接发送一段经历。后续修改继续用自然语言说明即可：

```text
把这段实习加进去，保持原来的样式。
底部有些空，重新平衡一下排版。
针对这份 JD 调整为数据产品方向，再导出一版。
```

目前已在 Codex、Kimi Work、WorkBuddy 和扣子空间中实际测试。

## 12 套模板

![12 套真实 HTML 简历模板](assets/demos/templates.png)

<details>
<summary><b>展开查看全部 12 套模板</b></summary>
<br>

<h3>实用系</h3>

<p>优先考虑招聘阅读顺序、信息密度与正式投递场景。</p>

<table>
<tr>
<td align="center"><img src="assets/previews/basic-a4.jpg" width="160"><br><b>basic-a4</b><br><sub>经典单栏 · ATS 友好</sub></td>
<td align="center"><img src="assets/previews/editorial.jpg" width="160"><br><b>editorial</b><br><sub>双栏 Grid · 字重层级</sub></td>
<td align="center"><img src="assets/previews/sidebar-compact.jpg" width="160"><br><b>sidebar-compact</b><br><sub>深色侧栏 · 高辨识度</sub></td>
<td align="center"><img src="assets/previews/timeline-grid.jpg" width="160"><br><b>timeline-grid</b><br><sub>时间轴 · 成长叙事</sub></td>
</tr>
<tr>
<td align="center"><img src="assets/previews/minimal-prose.jpg" width="160"><br><b>minimal-prose</b><br><sub>克制单栏 · 留白舒展</sub></td>
<td align="center"><img src="assets/previews/corporate-classic.jpg" width="160"><br><b>corporate-classic</b><br><sub>外企经典 · 内容优先</sub></td>
<td align="center"><img src="assets/previews/gov-red.jpg" width="160"><br><b>gov-red</b><br><sub>党政风 · 庄重规范</sub></td>
<td align="center"><img src="assets/previews/folio-ledger.jpg" width="160"><br><b>folio-ledger</b><br><sub>年报档案 · 编号索引</sub></td>
</tr>
</table>

<h3>个性系</h3>

<p>保留完整的设计语言，适合技术、设计与创意岗位。</p>

<table>
<tr>
<td align="center"><img src="assets/previews/mono-raw.jpg" width="160"><br><b>mono-raw</b><br><sub>Brutalist · 等宽排版</sub></td>
<td align="center"><img src="assets/previews/code-poetry.jpg" width="160"><br><b>code-poetry</b><br><sub>源代码隐喻 · 极客风</sub></td>
<td align="center"><img src="assets/previews/swiss-neue.jpg" width="160"><br><b>swiss-neue</b><br><sub>瑞士主义 · 隐形网格</sub></td>
<td align="center"><img src="assets/previews/bauhaus.jpg" width="160"><br><b>bauhaus</b><br><sub>包豪斯几何 · 三原色点缀</sub></td>
</tr>
</table>

</details>

模板不是简单换色。每套模板都有独立的信息结构、字号层级、间距节奏与适用场景。

## AI 会自动处理什么

- 根据经历和目标岗位整理内容，保留真实事实，不编造指标
- 需要时先打磨 YAML（紧句、强动词、JD 关键词），给出 before/after，再套官方模板
- 区分教育、实习、项目与能力，避免经历放错位置
- 根据内容多少调整字号、行距与段落间距
- 尽量保持一页，并避免文字溢出、重叠或异常换行
- 保持头像原色，确保二维码清晰且不被遮挡
- 导出后检查整页效果，发现问题继续修改

## Star History

<a href="https://www.star-history.com/?repos=KevinYoung-Kw%2Fvibe-resume-skill&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=KevinYoung-Kw/vibe-resume-skill&type=date&theme=dark&legend=top-left&sealed_token=MGIwE7UOti3rlRQhmUe4-jfNj-wVj54h-tryO1DkXRbrtetNAtNq5028PtHQLc7VgTAMh8tTS_urWW5CDoxb7o7xEiKrKO0DFtbynQNZmqlwWU5ySWUKGeZjSn2JemO-5cIcYE1TthUw0ReUs-L75kyg7TNNdHXZI-9nTDPtBuVebQCK9EGsPcXiED8O" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=KevinYoung-Kw/vibe-resume-skill&type=date&legend=top-left&sealed_token=MGIwE7UOti3rlRQhmUe4-jfNj-wVj54h-tryO1DkXRbrtetNAtNq5028PtHQLc7VgTAMh8tTS_urWW5CDoxb7o7xEiKrKO0DFtbynQNZmqlwWU5ySWUKGeZjSn2JemO-5cIcYE1TthUw0ReUs-L75kyg7TNNdHXZI-9nTDPtBuVebQCK9EGsPcXiED8O" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=KevinYoung-Kw/vibe-resume-skill&type=date&legend=top-left&sealed_token=MGIwE7UOti3rlRQhmUe4-jfNj-wVj54h-tryO1DkXRbrtetNAtNq5028PtHQLc7VgTAMh8tTS_urWW5CDoxb7o7xEiKrKO0DFtbynQNZmqlwWU5ySWUKGeZjSn2JemO-5cIcYE1TthUw0ReUs-L75kyg7TNNdHXZI-9nTDPtBuVebQCK9EGsPcXiED8O" />
 </picture>
</a>

<!-- yarkr:install:start -->
## Install with Yarkr

This repo is indexed on [Yarkr](https://yarkr.com/arks/kevinyoung-kw/vibe-resume-skill) as the ark [kevinyoung-kw/vibe-resume-skill](https://yarkr.com/arks/kevinyoung-kw/vibe-resume-skill), so its skills install into Claude Code, Codex, Cursor and other agent harnesses with one command.

### CLI

Install the whole ark, which Yarkr keeps equal to this repo:

```bash
npx yarkr-cli sync kevinyoung-kw/vibe-resume-skill
```

Or add individual skills:

```bash
npx yarkr-cli add skill:kevinyoung-kw/vibe-resume-skill/html-resume-builder
```

No Node.js? `curl -fsSL https://yarkr.com/install.sh | sh` (macOS, Linux) or `irm https://yarkr.com/install.ps1 | iex` (Windows PowerShell) installs `yarkr` as a standalone binary; then type `yarkr` in place of `npx yarkr-cli`.

### MCP

Connect your agent to the ark over MCP:

```bash
npx yarkr-cli mcp add kevinyoung-kw/vibe-resume-skill
```

Or point any MCP client at `https://api.yarkr.com/functions/v1/api/mcp/o/kevinyoung-kw/vibe-resume-skill`.
<!-- yarkr:install:end -->

## Contributing

欢迎提交 Issue、文档修正和模板建议。新模板需要经过完整预览与质量检查后才会加入。

## License

[CC BY-NC 4.0](LICENSE)。个人与非商业用途可按许可证使用；商业使用请联系作者。

---

<p align="center">
  <img src="assets/wechat-qr.jpg" width="220" alt="公众号：水的实践说"><br>
  <sub>关注公众号「水的实践说」获取更多 AI 实践内容</sub>
</p>
