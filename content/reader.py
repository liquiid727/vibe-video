"""把分章口播、表演提示和自制插图排成可离线使用的对读台本。"""
import base64
import json
from html import escape
from pathlib import Path
import re


# 图片按报道原址加载，离线保留本地插画。
NEWS = {
    '00-open.svg': ('深圳腾讯大厦前的长队 · 3 月 6 日','深圳特区报 · 3 月 9 日','https://pub.timedg.com/s/2026-03/09/AP69ae8a53e4b0a0e2a292df70.html','https://pub.timedg.com//images/202603/09/69ae8a53e4b0a0e20db7957f.jpeg'),
    '01-desk.svg': ('市民带电脑到安装现场 · 3 月 6 日','深圳特区报 · 3 月 9 日','https://pub.timedg.com/s/2026-03/09/AP69ae8a53e4b0a0e2a292df70.html','https://pub.timedg.com//images/202603/09/69ae8a53e4b0a0e20db79581.jpeg'),
    '06-factory.svg': ('南钢智慧运营中心','华为供图 · 10 月 27 日发布','https://www.huawei.com/cn/news/2026/10/nisco-yuanye-steelmodel','https://www-file.huawei.com/dam/asset/view/261027-02.jpg'),
    '08-queue.svg': ('回到深圳安装桌旁 · 3 月 6 日','深圳特区报 · 3 月 9 日','https://pub.timedg.com/s/2026-03/09/AP69ae8a53e4b0a0e2a292df70.html','https://pub.timedg.com//images/202603/09/69ae8a53e4b0a0e20db79583.jpeg'),
}

PRODUCTS = {'dots': {'name': 'OpenAI · Dots',
          'url': 'https://openai.com/index/introducing-dots/',
          'images': [['反馈整理',
                      'https://images.ctfassets.net/kftzwdyauwt9/1xROyxcQu9wVqdHbbOjetz/4598e195e1e8acb11b66dd7f340fde12/introducing-dots-carousel-feedback.png'],
                     ['数据分析',
                      'https://images.ctfassets.net/kftzwdyauwt9/2ADI0hAjbA1bMau54PP90I/449d54baf7746f6f73a3c5fdfe5fecb3/introducing-dots-carousel-analysis.png'],
                     ['提案',
                      'https://images.ctfassets.net/kftzwdyauwt9/6FLrjxbFjTxYrhc6wKch43/85e34bf667a7837764568873e39a21b7/introducing-dots-carousel-proposal.png'],
                     ['内容制作',
                      'https://images.ctfassets.net/kftzwdyauwt9/2Fkq1Gdj9qCPROo9D0OcYV/b0f10d9782bad4c8fe13545441a38a30/introducing-dots-carousel-content.png'],
                     ['发布计划',
                      'https://images.ctfassets.net/kftzwdyauwt9/1NZB4F7BL01EyZAiEQdj12/40b5d5cc58214ea082c25d136fb08ebf/introducing-dots-carousel-launch.png']],
          'videos': [['活动记录说明 ↗','https://openai.com/security-and-privacy/dots-privacy/'],['播放介绍', 'https://cdn.openai.com/ctf-cdn/dots/media/dots-intro-light-3748f20cb2d89530.mp4']]},
 'star': {'name': '制作组访谈 · 澎湃号',
          'url': 'https://www.thepaper.cn/newsDetail_forward_34598484',
          'images': [['咖啡馆', 'https://imgpai.thepaper.cn/pphimage/20261201/9b4b514a-6eee-4df0-a192-be415ec0fdea.jpg'],
                     ['吧台对话', 'https://imgpai.thepaper.cn/pphimage/20261201/fdc15ecd-6e6e-4473-9ee2-ffa13d8d7ed9.jpg'],
                     ['烹饪界面', 'https://imgpai.thepaper.cn/pphimage/20261201/d6a1b2bf-dc34-4cae-9ec1-230f0618d829.jpg'],
                     ['访谈现场', 'https://imgpai.thepaper.cn/newpai/image/media/1796614438309_4RxpFy_1796614438455.jpg'],
                     ['星球地图', 'https://imgpai.thepaper.cn/pphimage/20261201/bb36edae-5391-4213-871e-6ce8b79b4722.jpg'],
                     ['雪地对话', 'https://imgpai.thepaper.cn/pphimage/20261201/0c331cb7-2f7d-4fbf-b447-fd5d5b0de944.jpg'],
                     ['田园采集', 'https://imgpai.thepaper.cn/pphimage/20261201/f447bfe0-19cc-4f05-a034-3915529eb67d.jpg'],
                     ['舞台互动', 'https://imgpai.thepaper.cn/pphimage/20261201/bfd4aa0c-b810-417a-92ba-ea9e1455b542.jpg'],
                     ['夜间聚会', 'https://imgpai.thepaper.cn/pphimage/20261201/91a293e1-3800-4932-bee9-a338061731f1.jpg']],
          'videos': [['三测体验 · B站 ↗','https://www.bilibili.com/video/BV1Jrhh6eEve/']]},
 'pub': {'name': 'PUBG · 42.1 公告配图',
         'url': 'https://pubg.com/en/news/10179',
         'images': [['宣传图 · 非实机', 'https://wstatic-prod-boc.krafton.com/common/news/20260612/kr5RhL8D.jpg']],
         'videos': [['CPC 产品介绍 ↗','https://www.youtube.com/watch?v=ukV-ZUJ1mTo'], ['现场演示 ↗', 'https://www.youtube.com/watch?v=OdtFL1CDDwc'],
                    ['技术回放 ↗', 'https://www.youtube.com/watch?v=JaD6ZFNQgU8']]},
 'sky': {'name': 'OpenAI · Skydive',
         'url': 'https://openai.com/index/meet-skydive/',
         'images': [['启动入口',
                     'https://images.ctfassets.net/kftzwdyauwt9/2LaaQFnFdEFT1Zd8U65sKK/8fed9d66c4e8fb2bf42c392b73e89992/skydive-chatgpt-entry-point.png'],
                    ['桌面操作',
                     'https://images.ctfassets.net/kftzwdyauwt9/5ON8TpNvUDmxxaoyZikbxL/83fc5ad49b8283ebe1a28876ed9550f6/skydive-macos-dock-hover.png']],
         'videos': [['官方演示 ↗', 'https://www.youtube.com/watch?v=suIHOhNhgao']]}}

PRODUCTS.update(json.loads(Path(__file__).with_name("gallery.json").read_text()))

CHAPTER = re.compile(r"## (\d{2})\s+\[([^\]]+)\]\([^)]+\)\s+(\d\d:\d\d–\d\d:\d\d)")
PICTURE = re.compile(r"!\[([^\]]*)\]\(([^)]+\.svg)\)")
DIRECTION = re.compile(r"【([^】]+)】\s*(.*)", re.S)
PRODUCTION = re.compile(r"\*\*\[(.+)\]\*\*")


def markup(text):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text))


def render_reader(md: str, dest: Path) -> None:
    """只读取连读稿中的章节内容。图像路径相对于生成的 HTML 文件。"""
    chapters, pictures, lines = [], {}, []
    hints = []
    current = None
    for part in re.split(r"\n\s*\n", md.strip()):
        part = part.strip()
        chapter = CHAPTER.fullmatch(part)
        if chapter:
            if chapters and chapters[-1][0] == len(lines):
                raise ValueError(f"第 {chapters[-1][1]} 章还缺口播段落")
            # 章末的拍摄注释跟随最后一句，不能串到下一章开头。
            if hints:
                lines[-1]["after"] = "".join(hints)
                hints = []
            number, title, times = chapter.groups()
            chapters.append((len(lines), number, escape(title), times))
            current = None
            continue
        if not chapters:
            continue
        if part.startswith("[现场照 · "):
            continue
        picture = PICTURE.fullmatch(part)
        direction = DIRECTION.fullmatch(part)
        note = PRODUCTION.fullmatch(part)
        if picture:
            caption, src = picture.groups()
            path = (dest.parent / src).resolve()
            if path not in pictures:
                data = base64.b64encode(path.read_bytes()).decode("ascii")
                pictures[path] = (len(pictures), data)
            current = pictures[path][0]
            caption = escape(caption)
            continue
        if note:
            hints.append(f'<p class="note">{markup(note[1])}</p>')
            continue
        if direction:
            hints.append(f'<p class="cue">{markup(direction[1])}</p>')
            part = direction[2]
        if part:
            if current is None:
                raise ValueError(f"第 {chapters[-1][1]} 章的首段口播前还缺一张配图")
            lines.append(dict(chapter=len(chapters)-1, picture=current, caption=caption,
                              before="".join(hints), speech=markup(part), after=""))
            hints = []
    if not lines or len(lines) <= chapters[-1][0]:
        raise ValueError("请为每章提供口播段落")
    if hints:
        lines[-1]["after"] = "".join(hints)

    news = {i: NEWS[path.name] for path,(i,_) in pictures.items() if path.name in NEWS}
    options = "".join(
        f'<option value="{start}" data-no="{num}" data-title="{title}" data-time="{times}">'
        f'{num}　{title}　{times}</option>'
        for start, num, title, times in chapters
    )
    frames = "".join(
        f'<img id="art-{i}" src="data:image/svg+xml;base64,{data}" alt="" hidden>'
        for i, data in pictures.values()
    )
    script = "\n".join(
        '<article data-chapter="{chapter}" data-art="{picture}" data-caption="{caption}">'
        '{before}<p class="speech">{speech}</p>{after}</article>'.format(**line)
        for line in lines
    )
    html = (PAGE.replace("/*PRODUCTS*/", json.dumps(PRODUCTS,ensure_ascii=False)).replace("/*NEWS*/", json.dumps(news,ensure_ascii=False)).replace("<!--options-->", options)
            .replace("<!--frames-->", frames)
            .replace("<!--script-->", script))
    dest.write_text(html, encoding="utf-8")


PAGE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data: https://pub.timedg.com https://www-file.huawei.com https://images.ctfassets.net https://imgpai.thepaper.cn https://wstatic-prod-boc.krafton.com https://assets.claude.com https://openclaw.ai https://www.microsoft.com https://blogs.nvidia.com https://www.deepseek.com https://api-docs.deepseek.com; media-src https://cdn.openai.com; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'">
<title>2026 Agent 年度回顾 · 导演对读</title>
<style>
:root {
  --ink:#123f38; --paper:#faf9f6; --soft:#5a7269; --rule:#dedfd6;
  --orange:#f47850; --mint:#92ddc1; --size:24px;
  color:var(--ink); background:var(--paper);
  font-family:"PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  font-synthesis:none; -webkit-text-size-adjust:100%;
}
* { box-sizing:border-box }
body { margin:0; height:100vh; height:100dvh; display:grid; grid-template-rows:auto minmax(0,1fr) auto; overflow:hidden }
h1,h2,p,figure { margin:0 }
button,select { font:inherit; color:inherit; cursor:pointer }
button { display:inline-flex; align-items:center; justify-content:center; gap:8px; border:0; background:none; padding:0 }
button:hover:not(:disabled),.jump:hover { color:#077762 }
button:disabled { opacity:.36; cursor:default }
:focus-visible,.jump:focus-within { outline:3px solid #139e80; outline-offset:3px }
svg { flex-shrink:0; width:20px; height:20px; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round }
.mono { font:500 14px/1.3 "SFMono-Regular",Consolas,monospace; font-variant-numeric:tabular-nums; letter-spacing:.035em }
header,footer { display:flex; align-items:center; gap:20px; padding:0 clamp(22px,3.6vw,76px); background:var(--paper) }
header { padding-block:16px; border-bottom:1px solid var(--rule); font-size:14px }
h1 { display:flex; align-items:center; gap:12px; font-size:19px; line-height:1.3; letter-spacing:.015em; font-weight:650 }
h1 svg { width:34px; height:34px }
h1 small { font-size:14px; font-weight:450; color:var(--soft); padding-left:14px; border-left:1px solid #c1ccc5 }
.jump { position:relative; display:flex; align-items:center; gap:8px; margin-left:auto; padding:10px 0; font-weight:550 }
.jump svg:last-of-type { width:14px; height:14px }
select { position:absolute; inset:0; width:100%; height:100%; opacity:0 }
#hints { line-height:1.3; white-space:nowrap; min-height:40px; font-weight:550 }
.switch { width:32px; height:19px; padding:3px; border-radius:12px; background:#a8b5b0 }
.switch::before { content:""; display:block; width:13px; height:13px; border-radius:100%; background:white }
[aria-pressed=true] .switch { background:var(--ink) }
[aria-pressed=true] .switch::before { margin-left:auto; background:var(--mint) }
.sizes { display:flex; align-items:center; border:1px solid #d3dad4; border-radius:9px; overflow:hidden }
.sizes button { width:42px; height:36px; font-weight:600 }
.sizes button:focus-visible { outline-offset:-3px }
#bigger { border-left:1px solid var(--rule); font-size:17px }
main { display:grid; grid-template-columns:52% 48%; min-height:0 }
figure { min-width:0; min-height:0; display:flex; flex-direction:column; justify-content:center; padding:clamp(16px,3vh,40px) clamp(22px,3.6vw,76px) }
.slate { display:flex; align-items:center; gap:16px; margin-bottom:10px }
#number { font-size:15px; color:#9c4327; font-weight:700 }
#time { color:var(--soft); margin-left:auto }
.slate:before { content:""; order:1; flex:1; height:1px; background:#d3d9ce }
#time { order:2 }
h2 { font-size:clamp(23px,2.1vw,38px); line-height:1.42; font-weight:650; text-wrap:balance; margin-bottom:clamp(16px,3vh,30px) }
#frame { position:relative; width:100%; max-height:100%; min-height:0; flex:0 1 auto; border-radius:12px; overflow:hidden }
#newsbar[hidden]{display:none} #newsbar {grid-column:span 2;display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:13px;margin-top:8px}
#newsbar a {color:var(--soft);text-decoration:underline}
#switchPic {background:#ffe6b2;border-radius:8px;padding:6px 10px;white-space:nowrap}
#frame img { display:block; aspect-ratio:16/9; width:100%; height:auto; max-height:calc(100dvh - 376px); object-fit:contain }
#frame [hidden] { display:none }
#frame .zoom { display:grid; place-items:center; position:absolute; bottom:12px; right:12px; width:32px; height:32px; border-radius:7px; background:#fffefaee; border:1px solid #123f3820 }
#frame .zoom svg { width:17px; height:17px }
figcaption { font-size:14px; line-height:1.6; color:var(--soft); margin-top:16px; display:flex; align-items:baseline; gap:13px }
#shot { flex-shrink:0; color:#1d594c; font-size:13px }
#caption { overflow-wrap:anywhere }
#script {
  position:relative; min-width:0; overflow-y:auto; overflow-anchor:none; overscroll-behavior:contain;
  background:#fffefa; border-left:1px solid var(--rule); padding:0 clamp(22px,3.6vw,72px);
  scrollbar-color:#bfcfc6 transparent; scrollbar-width:thin;
}
#script:focus-visible { outline-offset:-3px }
#script::after { content:""; display:block; height:var(--spacer,60vh) }
article { position:relative; padding:clamp(22px,4vh,40px) 0; cursor:pointer; color:#61746f; overflow-wrap:anywhere }
article+article { border-top:1px solid #e4e5df }
article[aria-current] { color:#102f2a }
article[aria-current]::before {
  content:""; position:absolute; left:clamp(-31px,-2vw,-14px); top:calc(clamp(22px,4vh,40px) + 6px);
  border:7px solid transparent; border-left:10px solid var(--orange);
}
.speech { font-size:var(--size); line-height:1.84; letter-spacing:.022em; font-weight:400; text-wrap:pretty }
strong { color:inherit; font-weight:680 }
article[aria-current] strong { background:linear-gradient(transparent 72%,#ffdb85 72%,#ffdb85 94%,transparent 94%) }
.cue,.note { color:#46695f; font-size:max(15px,calc(var(--size) * .66)); line-height:1.6; font-weight:500; margin-bottom:10px }
.cue::before { content:""; display:inline-block; height:.85em; width:1.15em; margin-right:.54em; vertical-align:middle;
  background:linear-gradient(#418874 0 0) left center/12% 42%,linear-gradient(#418874 0 0) 33% center/12% 100%,
  linear-gradient(#418874 0 0) 66% center/12% 68%,linear-gradient(#418874 0 0) right center/12% 36%; background-repeat:no-repeat }
.note { padding:8px 12px; color:#79562a; background:#fbf2db; border-radius:5px }
.speech+.note { margin:14px 0 0 }
.clean .cue,.clean .note { display:none }
footer { position:relative; padding-top:14px; padding-bottom:max(14px,env(safe-area-inset-bottom)); font-size:14px }
#track { position:absolute; inset:0 0 auto; height:3px; background:#dfe3db }
#progress { height:100%; background:#2b8d72 }
.help { color:var(--soft); margin-right:auto }
kbd { font:inherit; font-size:13px; padding:1px 5px; color:var(--ink); background:#f0f0e9; border:1px solid #dadfd5; border-radius:4px }
#count { color:var(--soft); white-space:nowrap }
#count b { font-weight:700; color:var(--ink) }
nav { display:flex; gap:10px }
nav button { height:46px; padding-inline:21px; border:1px solid #becdc5; font-size:16px; border-radius:9px; font-weight:550 }
#next { background:var(--ink); border-color:var(--ink); color:white }
#next:hover:not(:disabled) { background:#205d4f }
nav svg { width:17px }
dialog { border:none; background:none; max-width:96vw; max-height:96dvh; margin:auto; padding:0; overflow:visible }
dialog::backdrop { background:#081b18ee }
dialog img { display:block; width:94vw; max-height:76dvh; object-fit:contain }
dialog p { color:white; text-align:center; margin-top:12px; font-size:15px; line-height:1.5 }
#close { position:fixed; right:max(12px,env(safe-area-inset-right)); top:max(12px,env(safe-area-inset-top)); background:#123f38dd; width:40px; height:40px; border:1px solid #ffffff99; color:white; border-radius:50% }
@media (max-height:640px) and (min-width:821px) {
  header,footer { padding-block:6px }
  h2 { font-size:21px; margin-bottom:10px }
  figcaption { margin-top:10px }
  #frame img { max-height:calc(100dvh - 267px) }
}
@media (max-width:820px) {
  header,footer { gap:14px; padding-inline:18px }
  header { padding-block:7px }
  h1 { font-size:16px; gap:6px }
  h1 small,.help,.jump svg:first-child { display:none }
  h1 svg { width:26px; height:26px }
  .jump { gap:3px }
  .sizes button { width:36px; height:34px }
  main { grid-template-columns:100%; grid-template-rows:auto minmax(0,1fr) }
  figure { padding:10px 20px 12px; display:grid; grid-template-columns:auto minmax(0,1fr); column-gap:10px }
  .slate { margin:0 }
  #number { font-size:13px }
  .slate:before,#time,figcaption { display:none }
  h2 { font-size:16px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; margin:0 }
  #frame { grid-column:span 2; margin-top:8px; height:min(49vw,27dvh); border-radius:7px }
  #frame img { max-height:100%; height:100% }
  #frame .zoom { bottom:4px; right:4px; width:26px; height:26px }
  #script { border-left:0; border-top:1px solid var(--rule); padding-inline:24px 18px }
  article { padding:18px 0 }
  article[aria-current]::before { left:-16px; top:24px; border-width:5px 5px 5px 8px }
  .cue,.note { font-size:14px; margin-bottom:7px }
  .speech { line-height:1.72 }
  footer { padding-top:9px; padding-bottom:max(8px,env(safe-area-inset-bottom)); justify-content:space-between }
  nav { gap:7px }
  nav button { height:42px; padding-inline:14px; font-size:15px; gap:5px }
  #count { font-size:13px }
}
@media (max-width:560px) {
  .long,.jump svg:last-child { display:none }
  header,footer { gap:10px; padding-inline:12px }
  h1 { font-size:15px }
  #hints { font-size:13px; gap:5px }
  .jump { font-size:13px }
  .jump svg:first-child { display:block; width:16px }
  .switch { width:27px; height:16px }
  .switch::before { width:10px; height:10px }
  .sizes button { width:33px }
  .sizes button#bigger { font-size:15px }
}
@media (max-width:374px) {
  header { gap:8px; padding-inline:9px }
  h1 svg,.jump svg:first-child { display:none }
  .sizes button { width:28px }
  nav button { padding-inline:9px }
}
@media (max-width:820px) and (orientation:landscape) {
  main { grid-template-columns:42% 58%; grid-template-rows:minmax(0,1fr) }
  #frame { height:min(21vw,40dvh) }
  figure { align-content:center }
  #script { border-top:0; border-left:1px solid var(--rule) }
}
#material {grid-column:span 2;display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
#material:empty,#clip[hidden],#frame[hidden]{display:none}
#material>* {font-size:13px;padding:6px 10px;background:#e2f3e9;text-decoration:none;color:var(--ink);border-radius:6px}
#material .chosen {background:var(--ink);color:white}
#clip {width:100%;aspect-ratio:16/9;max-height:42vh;background:#103a32;grid-column:span 2}
@media(max-width:820px){#clip{max-height:23vh}#material{flex-wrap:nowrap;overflow:auto;max-width:88vw}#material>*{white-space:nowrap}}
#material {position:relative;flex-wrap:nowrap;overflow-x:auto;max-width:100%;min-width:0;align-items:center;padding-bottom:3px}
#material button {flex:none;display:grid;justify-items:center;gap:3px;padding:5px;font-size:12px}
#material img {width:86px;height:46px;object-fit:contain;background:white;border-radius:3px}
#material a {flex:none;white-space:nowrap}
#material button:has(img[hidden]){min-width:72px}
@media(max-width:820px){#material {max-width:88vw}#material img{width:69px;height:36px}}
@media(max-height:600px){#material img{display:none}}
</style>
</head>
<body>
<header>
  <h1>
    <svg viewBox="0 0 36 36" aria-hidden="true" stroke-width="2">
      <rect x="3" y="13" width="30" height="19" rx="3" fill="#123f38"/>
      <path d="M3 13 2 7l29-5 1 6Z" fill="#ffd16c"/><path d="m8 12 3-6m7 4 3-6m7 4 2-5"/>
      <path d="M9 21h18M9 26h11" stroke="#fffdf8"/><circle cx="27" cy="26" r="2.2" stroke="none" fill="#f47850"/>
    </svg>
    <span><span class="long">2026 </span>Agent 年度回顾</span><small>导演对读</small>
  </h1>
  <label class="jump">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h13M8 12h13M8 18h13M3 6h.5M3 12h.5M3 18h.5"/></svg>
    <span>章节<span class="long">目录</span></span>
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 9 7 7 7-7"/></svg>
    <select id="chapters" aria-label="跳转到章节"><!--options--></select>
  </label>
  <button id="hints" aria-pressed="true" aria-label="显示导演提示"><span class="switch"></span><span><span class="long">导演</span>提示</span></button>
  <div class="sizes">
    <button id="smaller" aria-label="缩小字号" title="缩小字号">A−</button>
    <button id="bigger" aria-label="放大字号" title="放大字号">A+</button>
  </div>
</header>
<main>
  <figure>
    <div class="slate mono"><span id="number"></span><span id="time"></span></div>
    <h2 id="title"></h2>
    <button id="frame" title="放大画面" aria-label="放大当前画面" aria-haspopup="dialog">
      <!--frames-->
      <span class="zoom"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5m6 0h5v5M4 15v5h5m6 0h5v-5"/></svg></span>
    </button>
    <video id="clip" controls playsinline hidden></video>
    <div id="material"></div>
    <div id="newsbar" hidden><a id="source" target="_blank" rel="noopener noreferrer"></a><button id="switchPic"></button></div>
    <figcaption><span id="shot" class="mono"></span><span id="caption"></span></figcaption>
  </figure>
  <section id="script" aria-label="口播稿，点击段落切换配图" tabindex="0"><!--script--></section>
</main>
<footer>
  <div id="track"><div id="progress"></div></div>
  <div class="help"><kbd>←</kbd> <kbd>→</kbd> 切段　<kbd>空格</kbd> 下一段　点击画面放大</div>
  <div id="count" class="mono" aria-live="polite"></div>
  <nav aria-label="逐段试读">
    <button id="prev"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>上一段</button>
    <button id="next">下一段<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button>
  </nav>
</footer>
<dialog aria-label="画面预览">
  <button id="close" aria-label="关闭预览"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M6 18 18 6"/></svg></button>
  <img alt=""><p></p>
</dialog>
<script>
const $ = id => document.getElementById(id)
const panel = $('script'), rows = [...panel.children], chapters = $('chapters')
const products = /*PRODUCTS*/
let productInfo
function material(row){
  const n = rows.filter(r=>r.dataset.chapter===row.dataset.chapter).indexOf(row)
  const k = row.dataset.chapter+'-'+n
  const selection = {
    '0-1':['6',0],'1-1':['27',1],'1-4':['19',2],'1-5':['19',3],'1-6':['dots',4],
    '2-1':['7',0],'2-2':['14',0],'2-4':['39',0],'2-5':['19',2],'2-6':['41',0],
    '2-7':['14',2],'2-8':['42',0],'2-9':['42',1],'2-10':['14',1],
    '3-0':['6',1],'3-2':['19',0],'3-7':['32',0],'3-8':['44',0],
    '4-0':['45',0],'4-1':['53',0],'4-2':['45',1],'4-3':['53',1],'4-4':['50',0],'4-5':['51',1],'7-1':['511',-1],
    '5-1':['7',0],'5-2':['7',6],'5-4':['7',1],'5-5':['7',4],'5-8':['14',3],'5-9':['14',1],
    '7-4':['513',-1],'7-6':['512',-1],'7-7':['510',-1],
    '3-1':['sky',0],'6-0':['dots',0],'6-1':['dots',1],
    '6-2':['dots',-1],'6-3':['star',0],'6-4':['star',1],'6-5':['star',-1],
    '6-6':['pub',0],'6-7':['pub',-1],'6-8':['pub',-1],'7-0':['sky',1]}[k]
  const bar=$('material'),clip=$('clip')
  function reset(){
    clip.pause();clip.hidden=true;$('frame').hidden=false
    clip.removeAttribute('src');clip.load()
  }
  reset();bar.replaceChildren();productInfo=null
  if(!selection)return
  const [key,start]=selection, group=products[key]
  function choose(i){
    reset()
    if(key==='dots')bar.querySelector('a[href$=".mp4"]').textContent='播放介绍'
    productInfo=[group.images[i][0]+' · '+group.name,group.name,group.url,group.images[i][1]+(group.images[i][1].includes('images.ctfassets.net')?'?w=1200&fm=webp&q=78':'')]
    preferPhoto=i!==-1
    Array.from(bar.querySelectorAll("button")).forEach((b,j)=>b.classList.toggle('chosen',i===j && preferPhoto))
    displayArt()
  }
  group.images.forEach(([label,url],i)=>{
    const btn=document.createElement('button')
    const thumb=new Image()
    thumb.alt='';thumb.referrerPolicy='no-referrer';thumb.loading='lazy'
    thumb.src=url+(url.includes('images.ctfassets.net')?'?w=1200&fm=webp&q=78':'')
    thumb.onerror=()=>thumb.hidden=true
    btn.append(thumb,document.createTextNode(label));btn.onclick=()=>{choose(i);btn.scrollIntoView({block:"nearest",inline:"nearest"})};bar.append(btn)
  })
  for(const [label,url] of group.videos){
    const link=document.createElement('a')
    link.textContent=label;link.href=url;link.target='_blank';link.rel='noopener noreferrer'
    if(url.endsWith('.mp4')) link.onclick=e=>{
      e.preventDefault()
      if(!clip.hidden){reset();link.textContent=label;return}
      clip.src=url;clip.hidden=false;$('frame').hidden=true
      link.textContent='返回截图'
      clip.play().catch(()=>{if(clip.hidden)return; reset();link.onclick=null;link.textContent='打开原视频 ↗'})
    }
    bar.prepend(link)
  }
  const i=Math.max(0,start)
  productInfo=[group.images[i][0]+' · '+group.name,group.name,group.url,group.images[i][1]+(group.images[i][1].includes('images.ctfassets.net')?'?w=1200&fm=webp&q=78':'')]

  preferPhoto=start>=0
  if(preferPhoto)bar.querySelectorAll("button")[i].classList.add('chosen')
  bar.scrollLeft=0
  if(start>0 && !group.videos.length)bar.scrollLeft=Math.max(0,bar.querySelectorAll("button")[start].offsetLeft-bar.offsetLeft-8)
}
const news = /*NEWS*/
const remote = new Image()
remote.referrerPolicy = 'no-referrer'
remote.hidden = true
$('frame').prepend(remote)
let preferPhoto = true
function displayArt(){
  const {art,caption}=rows[active].dataset
  const info=productInfo || news[art]
  const local=$('art-'+art)
  if (image) image.hidden=true
  $('newsbar').hidden=!info
  image=local
  if(info){
    const [title,credit,href,url]=info
    $('source').href=href
    $('source').textContent=credit+' ↗'
    if(preferPhoto && remote.src!==url) remote.src=url
    if(preferPhoto && remote.complete && remote.naturalWidth) image=remote
    $('switchPic').textContent=image===remote?'看插图':preferPhoto?(remote.complete?'重试图片':'加载中…'):'看原图'
  }
  if(productInfo) $('material').querySelectorAll('button').forEach(btn=>btn.classList.toggle('chosen', image===remote && btn.textContent===productInfo[0].split(' · ')[0]))
  image.hidden=false
  image.alt=image===remote?info[0]:caption
  $('caption').textContent=image.alt
}
remote.onload=remote.onerror=displayArt
$('switchPic').onclick=()=>{
  if(!$('clip').hidden)$('material a').click()
  preferPhoto=image!==remote
  if(preferPhoto && !remote.naturalWidth)remote.removeAttribute('src')
  displayArt()
}
const dialog = document.querySelector('dialog')
const pad = n => String(n).padStart(2, '0')
let active = -1, image, size = window.innerWidth <= 820 ? 20 : 24

function show(index) {
  if (active === index) return
  if (active >= 0) rows[active].removeAttribute('aria-current')
  active = index
  const row = rows[active]
  row.setAttribute('aria-current','true')
  const {chapter, art, caption} = row.dataset
  chapters.selectedIndex = Number(chapter)
  const {no, title, time} = chapters.selectedOptions[0].dataset
  $('number').textContent = 'CH. ' + no
  $('title').textContent = title
  $('time').textContent = time
  preferPhoto=true
  material(row)
  displayArt()
  $('shot').textContent = '图 ' + pad(Number(art) + 1)

  $('count').innerHTML = '<b>' + pad(index+1) + '</b> / ' + pad(rows.length) + ' 段'
  $('prev').disabled = index === 0
  $('next').disabled = index === rows.length-1
  $('progress').style.width = ((index+1) / rows.length * 100) + '%'
}
function jump(i) {
  const index = Math.max(0, Math.min(rows.length-1, i))
  show(index)
  panel.scrollTop = rows[index].offsetTop
}
function fit() {
  document.documentElement.style.setProperty('--size', size + 'px')
  $('smaller').disabled = size <= 16
  $('bigger').disabled = size >= 38
  const last = rows[rows.length-1]
  panel.style.setProperty('--spacer', Math.max(0, panel.clientHeight - last.offsetHeight) + 'px')
  jump(active)
}
panel.addEventListener('scroll', () => {
  const offset = panel.scrollTop + Math.min(54, panel.clientHeight * .16)
  let i = 0
  while (i + 1 < rows.length && rows[i+1].offsetTop <= offset) i++
  show(i)
}, {passive:true})
panel.addEventListener('click', event => {
  const row = event.target.closest('article')
  if (row && !window.getSelection().toString() && row !== rows[active]) jump(rows.indexOf(row))
})
$('prev').onclick = () => jump(active - 1)
$('next').onclick = () => jump(active + 1)
chapters.onchange = () => { jump(Number(chapters.value)); panel.focus({preventScroll:true}) }
$('smaller').onclick = () => { size -= 2; fit() }
$('bigger').onclick = () => { size += 2; fit() }
$('hints').onclick = () => {
  const clean = panel.classList.toggle('clean')
  $('hints').setAttribute('aria-pressed', String(!clean))
  fit()
}
$('frame').onclick = () => {
  dialog.querySelector('img').src = image.src
  dialog.querySelector('img').alt = image.alt
  dialog.querySelector('p').textContent = image.alt
  dialog.showModal()
}
$('close').onclick = () => dialog.close()
dialog.onclick = event => { if (event.target === dialog) dialog.close() }
document.addEventListener('keydown', event => {
  if (event.metaKey || event.ctrlKey || event.altKey || dialog.open || event.target === chapters) return
  if (event.key === ' ' && event.target.closest('button')) return
  if (!['ArrowLeft','ArrowRight',' ','Home','End'].includes(event.key)) return
  event.preventDefault()
  if (event.key === 'Home') jump(0)
  else if (event.key === 'End') jump(rows.length - 1)
  else jump(active + (event.key === 'ArrowLeft' || event.shiftKey ? -1 : 1))
})
window.addEventListener('resize', fit)
fit()
</script>
</body>
</html>
"""
