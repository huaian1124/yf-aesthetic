# yf-aesthetic

用于网页与应用的视觉设计、改版和审查。先从参考里提炼决策，再用真实内容与项目组件构图，收掉无信息装饰，最后查浏览器中的极端内容、布局位移和交互状态。内含 16 条排版、色彩与可读性规则。

## 安装与使用

1. 下载 `yf-aesthetic-v1.1.0.zip`。 [v1.1.0 发布页](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.1.0)
2. 解压到项目的 `.agents/skills/`，确认入口是 `.agents/skills/yf-aesthetic/SKILL.md`。 [Codex 技能发现规则](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
3. 在 Codex 中调用，例如 `$yf-aesthetic 审查深色仪表盘的字号层级、数字跳变、对比度和焦点状态。`

## 分层测试

- 快速层运行 `python -X utf8 tests/check_skill.py`，一次读取检查元数据、规则参数和四个反例。
- 行为层在真实 Codex 项目检查技能发现，再用同一组长文和深色结算任务比较调用与审查输出。
- 发布层核对标签、默认分支与匿名下载包。用时及测量口径见 [验收记录](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.1.0)。

## 设计来源

- 参考拆解、组件复用与浏览器打磨。 [Machina 原帖](https://x.com/EXM7777/status/2130694234227478676) · [extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste) · [Taste Skill](https://github.com/Leonxlnx/taste-skill)
- 构图克制、圆角与视觉细节、极端数据和位移检查。 [Impeccable](https://github.com/pbakaus/impeccable/blob/main/skill/reference/craft-floor.md) · [Jakub Krehel](https://github.com/jakubkrehel/make-interfaces-feel-better) · [Emil Kowalski](https://aiforui.dev/polish)
- 原版的设计定位、键盘审查与无障碍参考。 [Anthropic](https://github.com/anthropics/skills/tree/main/skills/frontend-design) · [Vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) · [WCAG](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
