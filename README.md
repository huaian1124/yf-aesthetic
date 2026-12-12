# yf-aesthetic

用一份中文 `SKILL.md` 设计、改进和审查网页与应用界面。保留 16 条排版、色彩与交互规则。能沿用的项目组件和有效测量直接复用，局部修改只复测受影响的部分。

[下载 v1.2.0 安装包](https://github.com/huaian1124/yf-aesthetic/releases/download/v1.2.0/yf-aesthetic-v1.2.0.zip) · [版本说明和验收资料](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.2.0) · [查看技能正文](SKILL.md)

## 安装

1. 把安装包解压到项目的 `.agents/skills/`，确认文件路径为 `.agents/skills/yf-aesthetic/SKILL.md`。如果已安装旧版，更新原位置即可。
2. 在项目中打开 Codex，输入 `$yf-aesthetic` 和具体任务。安装只需这个文件，不依赖脚本或联网。其他客户端按各自的技能目录放置。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

## 三种用法

- **新建**　`$yf-aesthetic 用这份真实内容做一页中英双语展览手册，参考我给的节目单，手机优先显示时间和地点。`
- **局改**　`$yf-aesthetic 保留结算页结构，只解决长金额让右边按钮跳动的问题。复测窄屏和文字放大后的费用栏。`
- **审查**　`$yf-aesthetic 只审查这页，不改文件。附上同版本的测量记录，合并同源问题，指出还缺哪些证据。`

已加载的正文不重读。已有记录只有在页面版本、环境、主题、视口和状态都适用时才复用。截图无法证明键盘操作或真实渲染值，缺少证据的结论会标为待实测。字体、色阶与栏宽是设计起点，按内容和现有规范调整。

## 本版变化

| 单文件指标 | v1.1.0 | v1.2.0 |
| --- | ---: | ---: |
| 正文连同元数据，UTF-8 字节 | 4,648 | 3,616 |
| 全文 token | 1,429 | 1,128 |
| 其中元数据 token | 56 | 35 |
| 安装包字节 | 2,913 | 2,462 |

按 `o200k_base` 分词。入口减少 301 个 token。实际请求还包含宿主上下文、工具和模型输出。发布页的离线 HTML 可切换三组真实渲染截图，并查看候选版计时、自动检查和匿名盲评。正式版补充了复用证据与报告门槛的要求，采用增量验证。

## 最少必要检查

| 变更 | 执行一次即可 |
| --- | --- |
| 只改仓库说明 | 核对改动的路径和链接 |
| 改技能正文 | `python -X utf8 tests/check_skill.py`，再按改动补一项对应的行为验证 |
| 改检查器 | **改用** `python -X utf8 tests/check_skill.py --self-test`，已含普通检查和 18 个反例 |
| 改安装位置、元数据或打包方式 | 核验发现路径、包内文件与源字节 |
| 发布 | 核对分支、标签、正式版和匿名下载内容 |

快速检查用 Python 3.9+ 标准库核对格式、编号和关键参数。它无法判定画面美感。对照实验与截图都留在验收资料里，日常使用无需运行。

## 设计依据

- 从题材、参考和项目规范中选择构图与识别细节，分别参考 [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)、[extract-taste](https://github.com/ibelick/skills/blob/main/skills/extract-taste/SKILL.md) 和 [Taste Skill](https://github.com/Leonxlnx/taste-skill)。
- 合并渲染检查、保留真实文案、定位焦点与错误提示，参考 [Impeccable](https://github.com/pbakaus/impeccable/blob/main/skill/reference/craft-floor.md)、[Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md) 和 [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)。
- 文字和控件的对比度阈值、重排及文字缩放分别参见 [WCAG 文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)、[重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) 和 [文字缩放](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)。`52ch` 是本轮试排的起点，实际行长取决于字体与文案。[CSS 的 ch 单位](https://www.w3.org/TR/css-values-4/#ch)
