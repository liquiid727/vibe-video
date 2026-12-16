"""本期的矢量插图。坐标以 1200 × 675 为基准，可等比放到 1920 × 1080。"""
from pathlib import Path
from html import escape
import re
from xml.etree import ElementTree as ET

STORY = Path(__file__).resolve().parent.parent / 'assets/story'
INK, GREEN, MINT = '#123F38', '#206854', '#92DDC1'
PAPER, WHITE, ORANGE, SUN = '#FAF9F6', '#FFFDF8', '#F47850', '#FFD16C'
FAINT, MUTED, PEACH = '#E2F3E9', '#476A60', '#FFE2D2'


def word(x, y, s, size, weight=600, color=INK, anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}" font-weight="{weight}">{escape(s)}</text>')


def mid(x, y, s, size, weight=600, color=INK):
    return word(x, y, s, size, weight, color, 'middle')


def box(x, y, w, h, fill=WHITE, r=22, stroke='none', width=3):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def path(d, color=INK, w=4, fill='none'):
    return (f'<path d="{d}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" fill="{fill}"/>')


def icon(name, x, y, side, turn=0):
    art = name in ('nap', 'lobster')
    src = STORY / ('art' if art else 'icons') / f'{name}.svg'
    body = re.search(r'<svg[^>]*>(.*)</svg>', src.read_text(), re.S)[1].strip()
    scale = side / (480 if art else 64)
    return f'<g transform="translate({x} {y}) rotate({turn} {side/2} {side/2}) scale({scale})">{body}</g>'


def dot(x, y, r, color):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def arrow(x1, x2, y):
    return path(f'M{x1} {y}H{x2}m-15 -13l15 13l-15 13', GREEN, 5)


def header(tag, title, note='', dark=False):
    color = WHITE if dark else INK
    return (dot(75, 69, 11, ORANGE) + word(102, 79, tag, 28, 650, MINT if dark else GREEN)
            + word(64, 173, title, 62, 800, color)
            + word(1136, 79, note, 25, 500, MINT if dark else MUTED, 'end'))


def make_story():
    frames = {}

    def add(ch, line, key, caption, body, background=PAPER):
        name = f'{ch:02d}-{key}.svg'
        assert (ch, line) not in frames and body
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" '
               'font-family="Inter, Arial, PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif">\n'
               f'<title>{escape(caption)}</title>\n{box(0,0,1200,675,background,0)}\n{body}\n</svg>\n')
        ET.fromstring(svg)
        (STORY / name).write_text(svg)
        frames[(ch, line)] = (name, caption)

    # 封面与片尾同一构图，最后一帧才关上电脑。
    body = dot(904, 335, 248, SUN) + icon('lobster', 652, 100, 510)
    body += dot(79, 87, 12, ORANGE) + word(106, 97, '2026   /   AGENT 年度回顾', 33, 700)
    body += word(60, 255, '为了省时间，', 83, 800) + word(60, 376, '先排个队。', 99, 850)
    body += path('M76 409 Q287 389 548 405', ORANGE, 10)
    body += word(66, 529, '深圳  ·  3 月 6 日', 40) + word(66, 586, 'OpenClaw 线下安装活动  /  插画示意', 27, 500, MUTED)
    add(0, 0, 'open', '冷开场 · 深圳的长队与一只戴工牌的“龙虾”', body, '#FAF4E4')

    body = header('00   /   先把时间往回拨', '这几年，我们怎么用 AI？', '观察视角  ·  非首发年份')
    body += path('M106 370 H1090', GREEN)
    for x, name, yr, desc in [(145,'chat','2022–23','写一段'),(448,'gear','2024','搭把手'),
                              (751,'check','2025','接个活'),(1054,'bell','2026','明天接着盯')]:
        body += dot(x, 370, 87, SUN if yr=='2026' else FAINT) + icon(name,x-63,307,126)
        body += mid(x, 265, yr, 40, 750) + mid(x, 535, desc, 40)
    body += mid(600, 617, '合上电脑，下一封邮件谁来看？', 34, 500, GREEN)
    add(0, 1, 'years', '从内容生成到跨天跟进 · 年份代表这一段的观察重点', body)

    body = header('01   /   1—3 月', '你也有这个文件夹吗？', '文件名为示意')
    body += icon('folder',70,224,350,-7)
    for i, name in enumerate(('终稿.docx','终稿改.docx','终稿改完打死也不改.docx')):
        y = 220+i*111
        body += box(461,y,668,93,WHITE if i<2 else SUN,15,INK)
        body += icon('paper',480,y+13,65) + word(572,y+62,name,40,650)
    body += word(70,618,'Cowork  ·  OpenClaw  ·  Codex',33,600,GREEN)
    add(1, 0, 'files', '年初 · 先猜猜哪份文件才是终稿', body)

    def route(tag, title, note, nodes, bottom, arrows=True):
        b = header(tag, title, note)
        for j, (name, first, second) in enumerate(nodes):
            x = 212 + j*388
            b += box(x-149,236,298,286,[FAINT,'#FBEAC4',PEACH][j],26)
            b += icon(name,x-51,253,102) + mid(x,414,first,39,750) + mid(x,475,second,30,500)
            if arrows and j<2:
                b += arrow(x+167,x+219,379)
        return b+mid(600,605,bottom,34,650,GREEN)

    body = route('01   /   4—8 月', '机器停了，活儿白干了吗？', '恢复流程示意',
                 [('pause','执行中断','过程被打断'),('paper','读取记录','上次做到哪儿'),('folder','核对文件','哪些已经保存')],
                 '能读回日志，还得确认实际结果。')
    add(1,3,'restart','年中 · 让接班的程序先查记录、再看文件',body)

    body = header('01   /   9—12 月','今天没合适的房子。明天呢？','场景示意')
    body += icon('bell',66,246,289,-7)
    for i,(title,sub) in enumerate([('9 月    Muse  /  Dots','等待新消息'),('10 月    DeepSeek 研究原型','等待新评论'),('11 月    Microsoft Autopilot','明确负责人')]):
        y=270+113*i
        body += word(411,y,title,40,750) + word(411,y+46,sub,30,500,GREEN)
    add(1,6,'waiting','年末 · 消息到来之后，谁接着处理？',body)

    body = header('01   /   12 月 15 日  ·  OpenAI 企业样本','占比翻了一倍。工作量呢？','来源  /  OpenAI',True)
    for i, (y,label,n) in enumerate([(259,'半年前',38),(401,'11 月底',76)]):
        body += word(65,y+53,label,34,600,WHITE) + box(238,y,850,77,'#2F574E',12)
        body += box(238,y,850*n/100,77,MINT if not i else SUN,12)
        body += word(258,y+56,str(n)+'%',51,800)
    body += word(66,566,'分母为企业输出 token 总量，按产品归类。',31,550,WHITE)
    body += word(66,615,'这组数据无法回答“干完了多少活”。',31,550,MINT)
    add(1,8,'share','Agent 类产品输出 token 的占比 · 38% 到 76%，不代表任务完成率',body,INK)

    body = header('02   /   打开同一个收件箱','明早的简报，写哪天？','两封模拟邮件')
    for i,(time,subject,date) in enumerate([('周一  18:00','原通知','周二 10:00'),('周一  23:58','更正','周四 10:00')]):
        x=65+555*i
        body += box(x,230,509,325,WHITE if not i else SUN,20,INK)
        body += icon('mail',x+29,255,81) + word(x+141,310,time,35,600)
        body += path(f'M{x+35} 360 h439',INK,2) + word(x+34,417,subject,33,550)
        body += word(x+31,505,date,67,800)
    body += mid(600,620,'MCP 接工具   /   Skills 存做法   /   Computer Use 操作界面',30,550)
    add(2,0,'inbox','两封邮件 · 到了第二天，简报该写哪天？',body)

    body = route('02   /   谁在值班？','一封邮件，三种“记住”','举例说明',
                 [('mail','上下文','原信和更正'),('chat','长期记忆','简报别写客套话'),('check','任务进度','读到第几封')],
                 '收到新邮件，再找回原来的任务。', arrows=False)
    add(2,3,'memory','材料、偏好、进度，分别承担什么职责',body)

    body = header('02   /   年度工程关键词','Harness Engineering','本片选题',True)
    for i,(label,sub,keys) in enumerate([('能动手','接入与操作','MCP   /   Skills   /   Computer Use'),
        ('能接续','选择与记忆','Context   /   Memory   /   Persistent Agent'),
        ('有边界','分工与授权','Multi-Agent   /   Sandbox   /   Agent Identity'),
        ('交得出','实际验收','Evals    ·    打开简报看日期')]):
        y=215+i*100
        body += box(64,y,1072,86,[FAINT,WHITE,'#FFEACB',SUN][i],14)
        body += word(90,y+55,label,35,750) + word(251,y+54,sub,28,550,GREEN) + word(438,y+55,keys,30,600)
    add(2,6,'harness','十个词，回到同一件事 · 谁能确保简报写的是周四？',body,INK)

    body = header('03   /   全球六家公司','一封邮件的三站','按产品切入点分组')
    for i,(name,question,who) in enumerate([('folder','在哪儿交代工作？','OpenAI  /  Anthropic'),('mail','谁在等下一封信？','Google  /  Meta'),('gear','公司里谁负责？','Microsoft  /  NVIDIA')]):
        y=225+i*135
        body += box(67,y,1066,117,[FAINT,'#FBEAC4',PEACH][i])
        body += icon(name,85,y+11,94)+word(213,y+75,question,40,700)+word(666,y+75,who,39,650)
    add(3,0,'companies','先看工作入口，再看跟进和企业责任',body)

    body = header('03   /   Google 与 Meta','临睡前，孩子问了一句……','生活场景推演')
    body += box(69,232,1062,168,INK,38) + path('M172 389 l-19 59 95 -59',INK,1,INK)
    body += mid(600,342,'“明天是不是要穿白衬衫？”',62,750,WHITE)
    body += icon('mail',83,468,117,-7) + word(233,524,'学校一周发了五封邮件。',41)
    body += word(233,585,'哪封说了算？',41,750,GREEN)
    add(3,3,'shirt','从跟踪学校通知，聊到朋友会变的饮食偏好',body,'#FAF4E4')

    body = route('03   /   Microsoft 与 NVIDIA','“请把报价发给客户。”','业务场景示意',
                 [('chat','任务由谁发起','负责人'),('paper','老王和王总','是同一客户吗'),('mail','发信之前','核对对象和权限')],
                 '分别观察身份管理和业务数据，不代表两家产品已集成。')
    add(3,6,'client','同一位客户的两个编号 · 谁授权，发给谁',body)

    body = header('04   /   DeepSeek','看模型分数，别漏掉脚注。','工具配置示意')
    for i, (title,desc,names) in enumerate([('Minimal','跑命令、改文件',['gear','paper']),('Standard','更完整的工具组合',['gear','paper','folder','cloud'])]):
        x=66+i*550
        body+=box(x,234,516,302,FAINT if i==0 else '#FFEACB')+word(x+30,306,title,50,750)
        for j,name in enumerate(names):
            body+=icon(name,x+32+j*112,339,84)
        body+=word(x+30,494,desc,32,550)
    body+=mid(600,607,'工具环境变了，成绩还能直接比吗？',35,650)
    add(4,0,'tools','DeepSeek Harness · 配置差异只作说明，不展示模拟跑分',body)

    body = route('04   /   DSH 研究原型','最慢的环节出现了。','工单示意  ·  非实测',
                 [('paper','18:30','交回安装说明'),('pause','等待审阅','保留工单状态'),('chat','次日 09:10','收到补充评论')],
                 'Router 分派   /   Worker 执行   /   新评论接回原工单')
    add(4,2,'ticket','同一张工单的两天 · 等人回复时，无需模型整夜推理',body)

    body=header('05   /   改期通知  ·  E17','简报写对了，日历呢？','架构示意')
    for i,(name,label,day,fill) in enumerate([('mail','邮件简报','周四',FAINT),('calendar','日历','周二',PEACH)]):
        x=65+554*i
        body+=box(x,231,510,304,fill)+icon(name,x+35,295,170)+word(x+252,336,label,40,600)
        body+=word(x+240,454,day,93,800)
    body+=mid(600,612,'Model  +  Context  +  Tools  +  Agent Loop  +  Environment  +  Guardrails',28,650)
    add(5,0,'calendar','回到那封改期邮件 · 写对了和改好了，各要检查什么？',body)

    body=header('05   /   六种应用形态','取决于你让它做什么。','可以组合使用')
    for i,(label,desc) in enumerate([('LLM Application','翻译通知'),('Knowledge Agent','查公司规定'),
                                      ('Tool Agent','查会议室'),('Agentic Workflow','按流程审批'),
                                      ('Autonomous Agent','找备选场地'),('Super-agent','持续等回信')]):
        x=65+(i%3)*365
        y=233+(i//3)*191
        body+=box(x,y,339,165,[FAINT,'#FBEAC4',PEACH][i%3])
        body+=mid(x+169,y+58,label,29,600,GREEN)+mid(x+169,y+126,desc,45,750)
    add(5,3,'forms','六个要求分别需要什么能力 · 只翻一句话就用第一种',body)

    body=header('05   /   十层技术栈','一封更正邮件，谁来接？','按职责分组  ·  非调用顺序',True)
    for i,(pair,label,action) in enumerate([('10 + 09','应用与业务','查空档，改动要批准'),('08 + 07','调度与运行框架','找回 E17 的进度'),
                                          ('06 + 05','上下文与记忆','选出最新的通知'),('04 + 03','工具与执行环境','读取日历，再看结果'),
                                          ('02 + 01','模型与基础设施','判断、排队、存储')]):
        y=212+84*i
        body+=box(65,y,882,71,[WHITE,FAINT,SUN,FAINT,WHITE][i],12)
        body+=word(86,y+47,pair,29,700,GREEN)+word(255,y+48,label,32,650)+word(571,y+48,action,30,500)
    body+=box(972,212,163,407,MINT,14)
    for i,s in enumerate(['权限','记录','评测','成本']):
        body+=mid(1054,288+i*91,s,37,750)
    add(5,7,'stack','十层图压成五组，右侧的治理贯穿所有层',body,INK)

    body=header('05   /   E17  ·  模拟断网','没有收到“修改成功”。','请先选，再揭晓')
    body+=icon('pause',487,203,226)
    for i,t in enumerate(['A    再点一次','B    先查一眼']):
        x=65+i*555
        body+=box(x,471,512,130,WHITE,22,INK,4)+mid(x+256,555,t,49,750)
    add(5,10,'vote','暂停两秒 · 网络断了，你会怎么做？',body,'#FAF4E4')

    body=route('05   /   E17  ·  模拟恢复','别急着发第二遍。','流程示意',
               [('calendar','回查原编号','同一场会 E17'),('check','周四 10:00','日历只有一条'),('mail','核对发送记录','送达仍待确认')],
               '知道日期改好了，仍要另查通知是否送达。')
    add(5,11,'answer','分开查日期、条目数量和发送记录',body)

    body=header('06   /   OpenAI Dots','狗能一起搬进来吗？','待实测  ·  模拟房源')
    # 画两幢小屋，条件与提醒的判断交给观众。
    for i,(tag,label,sub,fill) in enumerate([('A','租金低','禁止养宠',PEACH),('B','预算内','允许带狗',FAINT)]):
        x=65+555*i
        body+=box(x,224,512,330,fill)
        body+=path(f'M{x+45} 373 l84 -74 84 74 v104 h-168Z', INK,6, WHITE)
        body+=path(f'M{x+25} 382l104 -93 104 93',INK,9)
        body+=box(x+98,400,62,76,SUN,6,INK,5)
        body+=mid(x+129,382,tag,45,800)+word(x+257,369,label,42)+word(x+257,450,sub,51,750)
    body+=mid(600,617,'活动记录和提醒时间，都要留着看。',32,600)
    add(6,0,'rent','先看一条禁宠房源，再等一条允许带狗的通知',body)

    body=header('06   /   《星布谷地》','再回到那家咖啡馆。','对话设计  ·  待实测')
    body+=icon('coffee',71,228,338,-6)
    body+=word(481,300,'上次聊过',34,600,GREEN)+word(475,384,'阳台、花盆、橙色。',60,800)
    body+=path('M483 423h587',INK,3)+word(481,496,'下次见到娜洛',34,600,GREEN)
    body+=word(475,575,'先不提颜色。',60,800)
    add(6,3,'cafe','同一个话题，隔次对话需要多少提示？',body,'#FAF4E4')

    body=header('06   /   PUBG Ally','你都拐弯了，队友呢？','技术访谈图解',True)
    body+=icon('gamepad',65,239,351,-8)
    for i,(label,explain) in enumerate([('听清楚','语音识别'),('看情况','端侧模型与游戏状态'),('跟上去','行为树控制即时动作')]):
        y=234+112*i
        body+=box(461,y,676,94,[WHITE,SUN,MINT][i],16)
        body+=word(489,y+61,label,38,750)+word(689,y+61,explain,34,550)
    body+=word(66,616,'约 20 亿参数  /  局内记忆与跨局偏好',32,550,MINT)
    add(6,6,'ally','语音、游戏状态和行为控制各自负责什么',body,INK)

    body=route('06   /   产业现场','同样叫交付，验收的人不同。','后续研究问题',
               [('wallet','采购','漏了运费吗'),('chat','客服','还要重说一遍吗'),('gear','排产','谁来确认')],'下一轮，换我们自己出题。', arrows=False)
    add(6,9,'industry','产业快切 · 一次只问一个问题',body)

    tests=[
        ('fraction','分饼','四比二大，所以……','哪块饼更大？','故意答错一次，看能不能自己改对。'),
        ('paper','读论文','组会上，最怕听见','“哪一页？”','从研究图谱回到论文第五页。'),
        ('slides','做汇报','整体挺好。','就改一个数。','在图表里把第四季度改到 480 单。'),
        ('wallet','查账单','地铁坐了两次，','午饭吃了几顿？','同金额看交易号，别忘了退款。'),
        ('kitchen','摆家电','冰箱挪好了。','人还进得来吗？','转个角度，看门口有没有被挡住。'),
        ('lamp','拍短片','十五秒种草。','经得起核对吗？','视频、分镜、文案，逐句对选品表。'),
    ]
    body=header('07   /   Wish-to-Work','我们许愿，它们交作业。','三家 × 六题  ·  未测')
    for i,(name,title,*_) in enumerate(tests):
        x=211+(i%3)*388
        y=211+(i//3)*213
        body+=icon(name,x-65,y,130,(-1 if i%2==0 else 1)*6)+mid(x,y+179,title,36,650)
    add(7,0,'wishes','同样六个愿望，交付后当场打开',body)
    for i,(name,title,setup,line,action) in enumerate(tests):
        body=dot(909,334,211,[SUN,MINT,PEACH][i%3])+icon(name,752,172,318,(-1 if i%2==0 else 1)*7)
        body+=dot(79,84,12,ORANGE)+word(105,95,f'T0{i+1}   /   {title}   ·   待实测',32)
        body+=word(62,265,setup,53,650)+word(61,377,line,71,800)
        body+=path('M70 445H641',GREEN,3)+word(66,535,action,32,550,GREEN)
        add(7,i+2,'task-'+str(i+1),f'第 {i+1} 题 · {action}',body,'#FAF4E4' if i%2==0 else PAPER)

    body=header('08   /   2027 展望','明年再来问一次。','个人预测  ·  待回访')
    body+=icon('paper',90,231,144,-7)+icon('bell',90,437,144,7)
    body+=word(282,283,'Vertical Agent   /   更懂行',45,750)+word(282,355,'两张报价里，谁漏了运费？',38,500)
    body+=path('M282 404 H1110',GREEN,3)
    body+=word(282,486,'Ambient Agent   /   知道何时开口',45,750)+word(282,557,'没发生变化的时候，能安静一点吗？',38,500)
    add(8,0,'next','2027 的两个猜想 · 往行业里走，也回到日常生活',body)

    body=dot(904,332,248,SUN)+icon('nap',642,89,515)
    body+=dot(80,91,12,ORANGE)+word(110,102,'2027   /   明年见',34,700)
    body+=word(63,269,'周二早上，',79,750)+word(58,382,'多睡一会儿。',87,800)
    body+=path('M76 423Q294 406 572 421',ORANGE,10)
    body+=word(68,553,'同样的六道题，明年再试。',37,550,GREEN)
    add(8,3,'night','合上电脑，回到那封周二改周四的邮件',body,'#FAF4E4')
    # 现场照片与这些段落的离线插图配对。
    for pos, key, original in [((1,2),'01-desk.svg',(1,0)), ((6,10),'06-factory.svg',(6,9)), ((8,0),'08-queue.svg',(8,0))]:
        src, caption = frames[original]
        (STORY/key).write_bytes((STORY/src).read_bytes())
        frames[pos] = (key,caption)
    return frames
