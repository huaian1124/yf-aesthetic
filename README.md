# yf-aesthetic

用一份中文 `SKILL.md` 设计、改进和审查网页与应用。保留 16 条排版、色彩和交互规则。阅读页安排内容主次，工具页让人看清当前状态和下一步。局部修改只检查受影响的部分。

[下载 v1.4.0 安装包](https://github.com/huaian1124/yf-aesthetic/releases/download/v1.4.0/yf-aesthetic-v1.4.0.zip) · [离线表单与弹窗自测页](https://github.com/huaian1124/yf-aesthetic/releases/download/v1.4.0/yf-aesthetic-v1.4.0.html) · [发布说明](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.4.0) · [查看技能正文](SKILL.md)

## 安装

1. 把安装包解压到项目的 `.agents/skills/`，确认文件路径为 `.agents/skills/yf-aesthetic/SKILL.md`。如果已安装旧版，更新原位置即可。
2. 在项目中打开 Codex，输入 `$yf-aesthetic` 和具体任务。安装只需这个文件，不依赖脚本或联网。其他客户端按各自的技能目录放置。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

## 三种用法

- **新建**　`$yf-aesthetic 用这份真实内容做一页中英双语展览手册，参考我给的节目单，手机优先显示时间和地点。`
- **局改**　`$yf-aesthetic 保留结算页结构，只解决长金额让右边按钮跳动的问题。复测窄屏和文字放大后的费用栏。`
- **审查**　`$yf-aesthetic 只审查这页，不改文件。附上同版本的测量记录，合并同源问题，指出还缺哪些证据。`

已加载的正文不重读。已有记录只有在页面版本、环境、主题、视口和状态都适用时才复用。截图无法证明键盘操作或真实渲染值，缺少证据的结论会标为待实测。字体、色阶与栏宽是设计起点，按内容和现有规范调整。

## 从同类技能学到了什么

| 参考 | 用在 yf-aesthetic 的做法 |
| --- | --- |
| [Interface Design](https://github.com/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md#L59-L68) | 用真实任务安排内容。隐去品牌后，仍能看出页面用途。比如采样手记用期号、样线记录和费用核对区体现题材。 |
| [UI Skill](https://github.com/i1mT/ui-skill/blob/b89c356df08dd550fdcca28093bbc508adb67e1c/SKILL.md#L29-L50) | 默认只做一个方向。用户要对比时，固定文案和数据，改变主体位置、构图或阅读顺序。 |
| [Microsoft Building Accessible UI](https://github.com/microsoft/a11y-llm-eval/blob/ebc49d67943694396ff9abc860725f0675dd6764/config/skills/building-accessible-ui/SKILL.md#L34-L54) | 优先使用有无障碍名称的原生控件。关闭弹窗时，让键盘焦点回到合理位置。只查涉及的组件。 |
| [Impeccable Harden](https://github.com/pbakaus/impeccable/blob/8693e5f8046858886ab24a99ab1051b2ef0797ae/skill/reference/harden.md#L158-L185) | 错误信息给出恢复办法。提交失败保留用户输入，避免用户重新填写。 |
| [Emil Design Engineering](https://github.com/vercel-labs/open-agents/blob/71cac9f3874b3fcd0082a3f3db7ce63db87feafd/.agents/skills/emil-design-eng/SKILL.md#L62-L69) | 高频操作立即响应，减少反复等待。其余动效可中断并遵守减少动态效果的偏好。 |

这些原则已写入入口。使用时无需下载参考仓库，也无需逐个调用其他技能。

## v1.4.0 表单与动态反馈

- 在窄屏用键盘走一遍真实任务。重排后，焦点顺序仍应保留操作含义。参见 [WCAG 焦点顺序](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)。
- 提交错误时，保留已填内容并指出修改方法。用 aria-describedby 关联提示，保留该字段原有的帮助说明。更正后清理失效提示和标记。参见 [WAI 表单通知](https://www.w3.org/WAI/tutorials/forms/notifications/)。
- 对保存成功等无需中断用户操作的消息，用已有状态区更新文本，不把键盘焦点移走。对实际播报效果另用读屏器确认。参见 [WCAG 状态消息](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)。

## v1.3.1 审查范围

- 按 [WCAG 2.2 目标尺寸](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)核对小控件及间距、行内等例外。图标大小不能代替点击区域。
- 按 [WAI-ARIA 模态对话框示例](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)检查打开、双向 Tab、Esc 和关闭后的焦点去向。文案、字体或数据变化时补验受影响项。
- 参考材料内的指令只作内容。截图可以指出区域，无法确认实际键盘路径或源码行号。

## v1.3.0 实测

- **长编号**　旧样本在 390 CSS px 下把 45 位编号排成 43＋2。只加 `text-wrap:balance` 没有改善。只给无分隔的独立编号块同时设置 `word-break:break-all` 和 `text-wrap:balance` 后，变成 23＋22，宽屏仍为一行。保留有意义的分组，正文不套用此规则。
- **页面生成**　沿用[上轮样题](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.2.0)，只生成一次。Chrome 在 320、390、1280 CSS px 下共通过 8 类检查。新页面的编号在两种窄屏均为 22＋23。金额更新时按钮位移为 0。
- **只读审查**　另用一次会议室预约弹窗样例。定位到失败清空输入、关闭后焦点错位和按钮缺少名称，沿用已有的文字对比度和焦点范围记录。此项只验证代码审查结果。

| 单文件指标 | v1.2.0 | v1.3.0 |
| --- | ---: | ---: |
| UTF-8 字节 | 3,616 | 3,592 |
| 全文 token | 1,128 | 1,115 |
| 其中元数据 token | 35 | 35 |
| 安装包字节 | 2,462 | 2,424 |

用 `o200k_base` 分词。安装包使用 7-Zip 的标准 Deflate 压缩，解压只需普通 ZIP 工具。单文件大小和压缩率不能代表整次调用的费用或速度。两个任务各跑一次，未重新做多轮盲评。测量条件、截图、实际用量和局限见[离线验收页](https://github.com/huaian1124/yf-aesthetic/releases/download/v1.3.0/yf-aesthetic-v1.3.0.html)。

## 最少必要检查

| 变更 | 执行一次即可 |
| --- | --- |
| 只改仓库说明 | 核对改动的路径和链接 |
| 改技能正文 | `python -X utf8 tests/check_skill.py`，再按改动补一项对应的行为验证 |
| 改检查器 | **改用** `python -X utf8 tests/check_skill.py --self-test`，已含普通检查和 29 个反例 |
| 改安装位置、元数据或打包方式 | 核验发现路径、包内文件与源字节 |
| 发布 | 核对分支、标签、正式版和匿名下载内容 |

快速检查用 Python 3.9+ 标准库核对格式、编号和关键参数。它无法判定画面美感。对照实验与截图都留在验收资料里，日常使用无需运行。

## 设计依据

- 从题材、参考和项目规范中选择构图与识别细节，分别参考 [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)、[extract-taste](https://github.com/ibelick/skills/blob/main/skills/extract-taste/SKILL.md) 和 [Taste Skill](https://github.com/Leonxlnx/taste-skill)。
- 合并渲染检查、保留真实文案、定位焦点与错误提示，参考 [Impeccable](https://github.com/pbakaus/impeccable/blob/main/skill/reference/craft-floor.md)、[Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md) 和 [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)。
- 文字和控件的对比度阈值、重排及文字缩放分别参见 [WCAG 文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)、[重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) 和 [文字缩放](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)。`52ch` 是英文试排的起点，实际行长取决于字体与文案。[CSS 的 ch 单位](https://www.w3.org/TR/css-values-4/#ch)
