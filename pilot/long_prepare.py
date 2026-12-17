import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VOICE = ROOT / 'content' / 'voice.md'
OUT = Path(__file__).resolve().parent

chapters = [
    ('00', '开场 · 深圳长队与 2022–2027', 0, 60, 'intro'),
    ('01', '这一年，AI 能帮我盯事了吗？', 60, 240, 'timeline'),
    ('02', '十个技术关键词速览', 240, 420, 'keywords'),
    ('03', '六家科技公司', 420, 600, 'companies'),
    ('04', '国内专题 · DeepSeek', 600, 720, 'deepseek'),
    ('05', '系统架构 · 从一封改期通知拆开看', 720, 960, 'architecture'),
    ('06', 'Dots、星布谷地、PUBG Ally 与产业案例', 960, 1140, 'cases'),
    ('07', '许愿式生产力测试', 1140, 1440, 'benchmark'),
    ('08', '展望 · 行业深度与环境智能', 1440, 1500, 'outlook'),
]

heading = re.compile(r'^##\s+(\d{2})\s+(.+?)\s*$')
image = re.compile(r'^!\[')
linkline = re.compile(r'^\[')
prompt = re.compile(r'^【')

sections = {}
current = None
for raw in VOICE.read_text().splitlines():
    line = raw.strip()
    m = heading.match(line)
    if m:
        current = m.group(1)
        sections[current] = []
        continue
    if not current or not line or line.startswith('#') or image.match(line) or linkline.match(line):
        continue
    if prompt.match(line) or line.startswith('**[') or line.startswith('['):
        continue
    line = re.sub(r'\*+', '', line)
    sections[current].append(line)

timeline = []
for number, title, start, end, kind in chapters:
    paras = sections.get(number, [])
    if not paras:
        paras = [title]
    span = (end - start) / len(paras)
    for i, text in enumerate(paras):
        a = start + i * span
        b = start + (i + 1) * span
        timeline.append({
            'chapter': number,
            'title': title,
            'kind': kind,
            'index': i,
            'start': round(a, 3),
            'end': round(b, 3),
            'text': text,
            'caption': text,
        })

(OUT / 'long_timeline.json').write_text(json.dumps({
    'duration': 1500,
    'fps': 30,
    'width': 1920,
    'height': 1080,
    'chapters': [{'number': n, 'title': t, 'start': s, 'end': e, 'kind': k} for n, t, s, e, k in chapters],
    'segments': timeline,
}, ensure_ascii=False, indent=2) + '\n')

# TTS uses the same segment schema as the short pilot, with the full chapter budget retained.
(OUT / 'long_lines.json').write_text(json.dumps([[x['start'], x['end'], x['text']] for x in timeline], ensure_ascii=False, indent=2) + '\n')
print(f'generated {len(timeline)} segments, duration 1500 seconds')
