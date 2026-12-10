from pathlib import Path
import re
from time import perf_counter

RULES = (
    ("衬线", r"2(?: 至 |–)3", "字高", "Display", "Text", "font-optical-sizing"),
    (r"1\.25", "16 / 20 / 25 / 31 / 39 / 49px", "留白"),
    ("16px", r"1\.4–1\.6", r"1\.1–1\.2", "45–75", "左对齐", "孤字", "孤行"),
    ("Kerning", "AV", "To", "Ty", "末行"),
    ("基线", "轮廓", "升部", "降部", "引号", "项目符号"),
    ("tabular-nums", "位数", "同列", "单位"),
    ("字体家族", "字重", "行高", "Sentence case", "letter-spacing"),
    ("60%", "30%", "10%", "饱和", "关键操作"),
    ("50 / 100 / 200 / 300 / 400 / 500 / 600 / 700 / 800 / 900", "OKLCH"),
    ("品牌色相", "暖灰", "冷灰"),
    ("环境色", "明度", "透明度", "阴影"),
    ("深灰", "独立", "color-scheme", "边框", "焦点"),
    ("默认、悬停、按下", "禁用", ":focus-visible", "Tab", "错误", "成功"),
    (r"至少(?:达到)? 4\.5:1", "实际背景", "文字、图标或形状", "图表"),
    ("text-secondary", "error", "success", "映射"),
    ("灰度", "换行", "光学对齐", "感知亮度", "视口", "实测比值"),
)
MARKER = re.compile(r"^(?:### |- \*\*)(\d{2})(?:｜| )", re.M)
ENTRY = Path(__file__).resolve().parents[1] / "SKILL.md"


def check_header(text):
    prefix, separator, body = text.removeprefix("---\n").partition("\n---\n")
    fields = dict(line.split(": ", 1) for line in prefix.splitlines() if ": " in line)
    if not text.startswith("---\n") or not separator or not body.strip():
        raise ValueError("入口须包含元数据和正文")
    if fields.get("name") != "yf-aesthetic" or not 1 <= len(fields.get("description", "")) <= 1024:
        raise ValueError("技能名称或描述无效")


def check_rules(text):
    markers = list(MARKER.finditer(text))
    numbers = [marker.group(1) for marker in markers]
    if numbers != [f"{number:02d}" for number in range(1, 17)]:
        raise ValueError(f"规则编号应连续覆盖 01–16，实际为 {numbers}")
    ends = [marker.start() for marker in markers[1:]] + [len(text)]
    for marker, end, terms in zip(markers, ends, RULES):
        section = text[marker.end():end]
        missing = [term for term in terms if not re.search(term, section)]
        if missing:
            raise ValueError(f"规则 {marker.group(1)} 缺少 {', '.join(missing)}")
    if "file:line" not in text or "待实测" not in text:
        raise ValueError("审查须能定位源码并标注待实测项")


def check_rejections(text):
    cases = (
        (check_header, text.replace("name: yf-aesthetic", "name: wrong", 1)),
        (check_rules, MARKER.sub("", text, count=1)),
        (check_rules, text.replace("4.5:1", "4.0:1", 1)),
        (check_rules, text.replace("tabular-nums", "proportional-nums", 1)),
    )
    for check, bad_text in cases:
        try:
            check(bad_text)
        except ValueError:
            continue
        raise AssertionError(f"{check.__name__} 未拒绝错误样本")


if __name__ == "__main__":
    text = ENTRY.read_text(encoding="utf-8")
    for label, check in (("元数据", check_header), ("16 条规则", check_rules), ("4 项反例", check_rejections)):
        start = perf_counter()
        check(text)
        print(f"{label}通过，用时 {(perf_counter() - start) * 1000:.3f} ms")
