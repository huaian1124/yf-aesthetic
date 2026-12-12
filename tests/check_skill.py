"""检查单文件入口的格式和关键约束。界面效果另用渲染和行为对照验证。"""
from pathlib import Path
import sys
from time import perf_counter

ENTRY = Path(__file__).resolve().parents[1] / "SKILL.md"
WORKFLOW = (
    "不重读", "不重复调用", "组件", "主任务", "参考", "真实内容", "阅读页", "工具页", "遮住品牌",
    "仅按需出多案", "换构图", "窄屏", "阅读和键盘顺序", "不改文件", "同因合报", "file:line", "证据", "推算", "待实测",
)
RULES = (
    ("衬线或无衬线", "2–3", "小写字高", "汉字", "Display", "Text", "font-optical-sizing:auto"),
    ("1.25 倍", "16/20/25/31/39/49px", "留白"),
    ("至少 16px", "1.4–1.6", "1.1–1.2", "45–75", "52ch", "中文", "左对齐", "限宽", "孤字", "孤行",
     "按组换行", "独立编号块", "word-break:break-all", "text-wrap:balance"),
    ("Kerning", "AV/To/Ty", "字距", "末行"),
    ("基线", "轮廓", "升部", "降部", "引号", "项目符号"),
    ("font-variant-numeric:tabular-nums", "位数", "同列", "单位", "overflow-wrap:anywhere"),
    ("字体家族", "字号", "字重", "行高", "字距", "Sentence case", "letter-spacing"),
    ("60/30/10", "饱和", "关键操作"),
    ("50、100 至 900，步长 100", "OKLCH", "感知亮度"),
    ("品牌色相", "暖灰", "冷灰"),
    ("环境色", "明度", "透明度", "阴影", "同心"),
    ("深灰", "独立", "color-scheme", "边框", "焦点", "降饱和"),
    ("原生控件", "无障碍名称", "触控区", "24×24 CSS px", "间距、行内等例外", "默认、悬停、按下、聚焦、禁用", ":focus-visible", "Shift+Tab",
     "遮挡", "移入焦点", "双向 Tab 留在框内", "Esc 关闭", "归还焦点", "红色", "绿色", "文字、图标或形状", "保留输入",
     "aria-invalid", "aria-describedby", "定位首错", "清除过期错误"),
    ("实际背景", "透明", "渐变", "前景", "比值", "门槛", "不舍入", "普通文字 ≥4.5:1，", "18pt", "14pt", "≥3:1。", "图表"),
    ("text-secondary", "error", "success", "映射", "主题"),
    ("复用同版本", "只补缺项", "只复测受影响项", "灰度", "换行", "光学对齐", "视口", "320 CSS px",
     "200%", "空态", "位移", "高频操作免动画", "prefers-reduced-motion", "role=status", "不抢焦点"),
)


def check_header(text):
    header, _, body = text.partition("\n---\n")
    prefix = "---\nname: yf-aesthetic\ndescription: "
    desc = header.removeprefix(prefix)
    if not header.startswith(prefix) or not body.strip() or not desc.strip() or len(desc) > 1024:
        raise ValueError("需要技能名称、有效描述和正文")
    if any(char in desc for char in ("\n", ": ", " #", "<", ">")):
        raise ValueError("本项目只用单行纯文本描述")


def check_rules(text):
    intro, *rules = text.partition("\n---\n")[2].split("\n- ")
    if len(rules) != 16 or len(RULES) != 16:
        raise ValueError("规则应覆盖 01–16")
    for term in WORKFLOW:
        if term not in intro:
            raise ValueError(f"流程缺少 {term}")
    for index, (rule, terms) in enumerate(zip(rules, RULES), 1):
        if not rule.startswith(f"{index:02d} "):
            raise ValueError(f"第 {index} 条编号错误")
        for term in terms:
            if term not in rule:
                raise ValueError(f"第 {index} 条缺少 {term}")


def check_rejections(text):
    for check, original, replacement in CASES:
        bad_text = text.replace(original, replacement, 1)
        if bad_text == text:
            raise AssertionError(f"反例未生效 {original}")
        try:
            check(bad_text)
        except ValueError:
            continue
        raise AssertionError(f"未拦截 {original} 被换成 {replacement!r}")


CASES = (
    (check_header, "name: yf-aesthetic", "name: wrong"),
    (check_header, "name:", "name: wrong\nname:"),
    (check_header, "description:", "description:\n"),
    (check_rules, "- 01 ", ""),
    (check_rules, "- 03 ", "- 02 "),
    (check_rules, "主任务", ""),
    (check_rules, "仅按需出多案", "默认出三案"),
    (check_rules, "推算", ""),
    (check_rules, "待实测", ""),
    (check_rules, "52ch", "100ch"),
    (check_rules, "按组换行", "截断"),
    (check_rules, "独立编号块", "全部正文"),
    (check_rules, "tabular-nums", "proportional-nums"),
    (check_rules, "overflow-wrap:anywhere", "white-space:nowrap"),
    (check_rules, "24×24 CSS px", "12×12 CSS px"),
    (check_rules, "间距、行内等例外", "统一判失败"),
    (check_rules, "双向 Tab 留在框内", "允许焦点逃逸"),
    (check_rules, "归还焦点", "丢弃焦点"),
    (check_rules, "保留输入", "清空输入"),
    (check_rules, "aria-describedby", "仅靠红框"),
    (check_rules, "清除过期错误", "保留旧错误"),
    (check_rules, "不抢焦点", "移动焦点到每条更新"),
    (check_rules, "阅读和键盘顺序", "截图"),
    (check_rules, "4.5:1", "4.0:1"),
    (check_rules, "4.5:1", "4.5:10"),
    (check_rules, "≥3:1", "≥2:1"),
    (check_rules, "不重复调用", "叠加调用"),
    (check_rules, "只复测受影响项", "全量重跑"),
    (check_rules, "prefers-reduced-motion", "motion"),
)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("用法：python tests/check_skill.py [--self-test]")
    text = ENTRY.read_text(encoding="utf-8")
    checks = [("元数据", check_header), ("16 条规则", check_rules)]
    if "--self-test" in sys.argv:
        checks.append((f"{len(CASES)} 项反例", check_rejections))
    for label, check in checks:
        start = perf_counter()
        check(text)
        print(f"{label}通过，用时 {(perf_counter() - start) * 1000:.3f} ms")
