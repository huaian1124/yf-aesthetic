# yf-aesthetic

`yf-aesthetic` 是一个用于设计、改进和审查网页及应用界面的 Agent Skill。它把 16 条视觉设计原则整理为可执行的工作方式，覆盖字体与排版、品牌色与主题、交互状态和渲染验收。

## 在 Codex 项目中使用

1. 从 [v1.0.0 发布页](https://github.com/huaian1124/yf-aesthetic/releases/tag/v1.0.0) 下载 Source code ZIP 并解压。
2. 在目标项目中创建 `.agents/skills/yf-aesthetic/`，把解压后的 `SKILL.md` 放入该目录。 [Codex 的技能发现规则](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
3. 打开项目，在对话中输入 `$yf-aesthetic` 并附上要处理的页面、截图或源码。如列表尚未刷新，重新打开 Codex。

## 调用示例

- `$yf-aesthetic 优化这篇中英混排文章的字号层级、容器宽度和窄屏标题换行。`
- `$yf-aesthetic 调整这个金融仪表盘的数列对齐和深色主题，验证数字更新、文本对比度和键盘焦点。`
- `$yf-aesthetic 审查这两张页面截图，按影响列出问题、建议和需要在浏览器复测的状态。`

## 设计来源

- 内容以原始的 16 条规则为基础。加入从受众、产品任务和真实数据出发的设计流程。 [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)
- 审查借鉴位置可定位、键盘焦点可实测、用极端内容验证排版的做法。 [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/references/command.md)
- 普通文本对比度与状态辨识分别参照 WCAG 的对应条款。 [W3C 对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [W3C 颜色使用](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- 目录名、元数据和入口采用 Agent Skills 格式。 [Agent Skills 规范](https://agentskills.io/specification)
