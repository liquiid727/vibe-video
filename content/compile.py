"""从各章整理连读稿、来源表，并检查片长、交付链接和试题。仅使用标准库。"""
import csv
import re
from pathlib import Path

from reader import render_reader, NEWS
from story import make_story

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
AS_OF = "2026-12-16"
TIME_RANGE = r"(\d\d:\d\d)–(\d\d:\d\d)"
CHAPTERS = [
    "timeline", "timeline", "keywords", "global", "deepseek",
    "architecture", "cases", "benchmark/briefs", "outlook",
]


def seconds(time):
    minutes, sec = map(int, time.split(":"))
    assert sec < 60, time
    return 60 * minutes + sec


def check_timing(ranges, start, end):
    cursor = start
    for left, right in ranges:
        assert cursor == left < right, (cursor, left, right)
        cursor = right
    assert cursor == end, (cursor, end)


def spoken_lines(num, text):
    if num == "04":
        # DeepSeek 的逐镜口播位于时间码与画面说明之间。
        lines = re.findall(r"^\| " + TIME_RANGE + r" \| ([^|]+) \|", text, re.M)
        assert len(lines) == 6
        return [line for _, _, line in lines]

    if num != "07":
        return re.findall(r"^> (.+)$", text, re.M)

    # 只读开场、每题前导和后续补录的结果。试题本身留给参赛产品。
    opening, questions = text.split("## 预先约定")
    spoken = re.findall(r"^> (.+)$", opening, re.M)
    leads = re.findall(r"^\*\*录屏前导\*\*　(.+)$", questions, re.M)
    assert len(leads) == 6
    for i, line in enumerate(leads, 1):
        spoken.extend([f"**[T{i:02d} · 录屏前导，待补三家实际交付]**", line])
    results = questions.split("## 结果段")[1]
    spoken.extend(re.findall(r"^> (.+)$", results, re.M) or [
        "**[23:30–24:00 · 按验收记录补一条最意外的结果、一次人工干预的代价与本次比较的限制。]**"
    ])
    return spoken


def check_chapter(num, text, start, end):
    if num == "04":
        # 这一章的分镜表使用章内相对时间。
        prefix, offset = r"^\| ", start
    else:
        prefix, offset = r"^###? [^\n]*?", 0
    parts = re.findall(prefix + TIME_RANGE, text, re.M)
    check_timing([(seconds(a) + offset, seconds(b) + offset) for a, b in parts], start, end)


def check_links(path, text):
    for href in re.findall(r"\]\(([^)]+)\)", text):
        if not href.startswith(("http", "#")):
            assert (path.parent / href.split("#")[0]).exists(), (path, href)


def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        header, *rows = csv.reader(file)
    assert all(len(row) == len(header) for row in rows), path
    return rows


def check_benchmark():
    rows = read_rows(BASE / "benchmark/runs.csv")
    expected = {(f"T{i:02d}", seat) for i in range(1, 7) for seat in "ABC"}
    assert len(rows) == 18 and {tuple(row[:2]) for row in rows} == expected

    orders = read_rows(ROOT / "pilot/report/input/monthly-orders.csv")
    assert [row[0] for row in orders] == [f"2026-{i:02d}" for i in range(1, 13)]
    quarters = [sum(int(r[1]) for r in orders[i:i+3]) for i in range(0, 12, 3)]
    assert quarters == [240, 320, 280, 360] and sum(quarters) == 1200

    bills = read_rows(BASE / "benchmark/bills.csv")
    categories = {row[0]: row[2] for row in bills}
    totals = {}
    for _, _, category, _, amount, note in {r[0]: r for r in bills}.values():
        if category in ("内部转账", "收入"):
            continue
        if category == "退款":
            category = categories[note.replace("退回", "")]
        totals[category] = totals.get(category, 0) - int(amount)
    assert totals == {"交通": 24, "订阅": 35, "餐饮": 102, "购物": 129}
    assert sum(totals.values()) == 290


def main():
    flow = (ROOT / "flow.md").read_text()
    row = r"^\| " + TIME_RANGE + r" \| \[(\d\d) (.*?)\]\(content/(.*?)\.md\)"
    schedule = re.findall(row, flow, re.M)
    assert [r[-1] for r in schedule] == CHAPTERS
    check_timing([(seconds(r[0]), seconds(r[1])) for r in schedule], 0, 1500)
    assert schedule[7][:2] == ("19:00", "24:00")

    narration = [
        "# 关掉对话框以后，AI 还在做什么？",
        f"[2026 Agent 技术年度回顾与 2027 展望](../flow.md) · 主持人连读稿 · {AS_OF}",
        "[看图排练](reader.html) · [产品图与视频索引](gallery.md) · [无提示纯口播](voice.md) · [图标](../assets/story/icons/README.md)\n\n【】内是表演提示，加粗处稍重读。方括号里的制作备注不用念。各章时间为剪辑预算。案例和第 07 章的实测结果，"
        "须在取得真实素材后更新。点击每章标题可以回查画面建议和证据。",
    ]
    frames = make_story()
    used = set()
    clean = narration[:2] + ["纯口播版。第 07 章仅含题目前导，录制后补实测结果。"]
    sources = {}
    for i, (start, end, num, title, path) in enumerate(schedule):
        assert int(num) == i
        text = (BASE / f"{path}.md").read_text()
        if path == "timeline":
            text = text.split("## 01　")[i]
        check_chapter(num, text, seconds(start), seconds(end))
        for label, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", text):
            _, nums = sources.setdefault(url, (label, []))
            if num not in nums:
                nums.append(num)
        spoken = spoken_lines(num, text)
        assert spoken, num
        narration.append(f"## {num}　[{title}]({path}.md)　{start}–{end}")
        clean.append(narration[-1])
        length, index = 0, 0
        for line in spoken:
            if line.startswith("**["):
                narration.append(line)
                continue
            if (i, index) in frames:
                filename, caption = frames[i, index]
                narration.append(f"![{caption}](../assets/story/{filename})")
                if filename in NEWS:
                    photo_title, credit, href, photo = NEWS[filename]
                    narration.append(f"[现场照 · {photo_title} · {credit}]({href}) · [查看原图]({photo})")
                    _, nums = sources.setdefault(href, (credit, []))
                    if num not in nums:
                        nums.append(num)
                used.add((i, index))
            cue = re.match(r"^【[^】]+】", line)
            if cue:
                narration.append(cue[0])
                line = line[cue.end():].lstrip()
            assert line and "【" not in line, line
            narration.append(line)
            clean.append(line.replace("**", ""))
            length += len(clean[-1])
            index += 1
        print(num, title, length, "字符")
    assert set(frames) == used, set(frames) - used
    print(len(used), "张插图，", sum(p.startswith("【") for p in narration), "条表演提示。")
    check_benchmark()
    output = BASE / "narration.md"
    draft = "\n\n".join(narration) + "\n"
    (BASE / "voice.md").write_text("\n\n".join(clean) + "\n")
    render_reader(draft, BASE / "reader.html")
    check_links(output, draft)
    for path in [ROOT / name for name in ("flow.md", "README.md", "DESIGN.md",
                                          "references/pilot-design.md", "pilot/README.md")] + list(BASE.rglob("*.md")):
        if path != output:
            check_links(path, path.read_text())

    output.write_text(draft)
    with (BASE / "sources.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["序号", "章节", "文中引用", "资料URL", "整理日", "画面使用状态"])
        for n, (url, (label, nums)) in enumerate(sources.items(), 1):
            writer.writerow([f"S{n:02d}", " / ".join(nums), label, url, AS_OF, "查证参考，素材权限另核"])
    print(len(sources), "个来源链接。时间码、本地引用和测试材料检查通过。")


if __name__ == "__main__":
    main()
