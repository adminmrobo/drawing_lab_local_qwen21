# -*- coding: utf-8 -*-
"""드로잉 연구실 · 로컬 그림편 빌드. 숫자는 모두 data/ 기록에서 계산한다."""
import csv, json, os, statistics as st, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SKILL = 'ai-lab-explainer-plain 1.6'
SITE = 'https://adminmrobo.github.io/drawing_lab_local_qwen21/'
AUTHOR = '글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a>'

# ---------------------------------------------------------------- 자료
def jobs():
    out = []
    for f in ['data/2511_reference/jobs_make_fail_70.jsonl', 'data/2511_reference/jobs_practice_54.jsonl']:
        out += [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()]
    return out
JOBS = jobs()
def tlog(files):
    d = {}
    for f in files:
        for r in csv.DictReader(open(f, encoding='utf-8-sig')):
            if r['status'] == 'ok':
                d[r['key']] = (float(r['seconds']), len(r['refs'].split(';')))
    return d
T25 = tlog(['data/2511_reference/log_make_fail_70.csv', 'data/2511_reference/log_practice_54.csv'])
T21 = tlog(['data/log_21_same_124.csv'])
def tstat(d):
    v = [s for s, _ in d.values()]
    one = [s for s, n in d.values() if n == 1]; two = [s for s, n in d.values() if n == 2]
    return dict(n=len(v), mean=round(st.mean(v), 1), mn=min(v), mx=max(v), total=round(sum(v) / 60),
                one=round(st.mean(one), 1), two=round(st.mean(two), 1), n1=len(one), n2=len(two))
S25, S21 = tstat(T25), tstat(T21)
LIM = {}
for r in csv.DictReader(open('data/limits_same.csv', encoding='utf-8-sig')):
    LIM.setdefault(r['limit_2.1'], []).append(r['key'])
CNT = {k: len(v) for k, v in LIM.items()}
ALT = {j['key']: j for j in JOBS}
GB = dict(unet=7256783064, clip=9350798360, vae=675509688)
GBs = {k: round(v / 1e9, 2) for k, v in GB.items()}
GBsum = round(sum(GB.values()) / 1e9, 2)
NUMS = dict(S25=S25, S21=S21, CNT=CNT, GBs=GBs, GBsum=GBsum, GBb=GB)

# ---------------------------------------------------------------- 조각
CH = {'작화선생': 'teacher', '박사': 'doctor', '하루': 'haru', '모아': 'moa', '시아': 'sia', '주판봇': 'jupanbot', '초파리': 'fruitfly',
      'X1': 'x1', 'X2': 'x2', 'X3': 'x3'}
EX = {'기쁨': 'e01', '놀람': 'e04', '설명': 'e07', '생각': 'e09', '보통': 'e13', '머쓱': 'e14', '뿌듯': 'e16', '반짝': 'e19', '땀': 'e20', '눈물': 'e21', '멍': 'e23', '충격': 'e24'}
def talk3(lines, pre=''):
    h = ''.join(f'<div class="line pop"><img src="{pre}assets/chars/{CH[n]}_{EX[e] if CH[n] in ("doctor","teacher","fruitfly","jupanbot","haru") else "e01"}.webp" alt="{n}({e})"><div class="bub"><span class="nm">{n}</span><span class="tx">{t}</span></div></div>' for n, e, t in lines)
    return f'<div class="talk anim">{h}</div>'
def talk(lines, pre=''):
    h = ''.join(f'<div class="line"><img src="{pre}assets/chars/{CH[n]}_e01.webp" alt="{n}"><div class="bub"><span class="nm">{n}</span>{t}</div></div>' for n, t in lines)
    return f'<div class="talk">{h}</div>'
QN = [0]
def quiz(q, opts, ans, exp, hint=''):
    QN[0] += 1
    b = ''.join(f'<button type="button" data-ok="{1 if i == ans else 0}">{o}</button>' for i, o in enumerate(opts))
    hn = f'<details><summary>힌트</summary>{hint}</details>' if hint else ''
    return f'<div class="quiz" data-exp="{html.escape(exp)}"><b>확인 퀴즈</b><p>{q}</p>{b}{hn}<div class="fb"></div></div>'
def img(k, side):
    p = {'2511': f'assets/img/ref2511/{k}.webp', '2.1': f'assets/img/qwen21_same/{k}.webp'}[side]
    return p
def big2(k, pre='', cap=''):
    a = ALT[k]['alt']
    return (f'<div class="big2"><div><img loading="lazy" src="{pre}{img(k,"2511")}" alt="{k} 2511 결과 — 요청: {html.escape(a)}"><div class="lb">2511 · {k}</div></div>'
            f'<div><img loading="lazy" src="{pre}{img(k,"2.1")}" alt="{k} 2.1 결과 — 요청: {html.escape(a)}"><div class="lb">2.1 · {k}</div></div></div>'
            + (f'<p class="lead">{cap}</p>' if cap else ''))
def step(no, title, tags, why, easy, field, dlg, panel, interp, ai_q, ai_a, note, qz, formula=''):
    t = ''.join(f'<span class="tag">{x}</span>' for x in tags)
    return f'''<section id="s{no}"><h2>단계 {no} · {title}</h2><div class="tags">{t}</div>
<div class="pair2"><div class="box teal"><h4>왜 이렇게 하나</h4>{why}</div>{formula or f'<div class="box"><h4>일상으로 치면</h4>{easy}<h4 style="margin-top:12px">그림 현장에서는</h4>{field}</div>'}</div>
{f'<div class="box"><h4>일상으로 치면</h4>{easy}<h4 style="margin-top:12px">그림 현장에서는</h4>{field}</div>' if formula else ''}
{talk(dlg)}{panel}
<div class="box blue"><h4>풀이</h4>{interp}</div>
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>{ai_q}</p><details><summary>답 보기</summary>{ai_a}</details></div>
<div class="box"><h4>주의할 점</h4>{note}</div>{qz}</section>'''

def kg_export(nodes, title):
    li = ''.join(f'<li><b>{t}</b> · {n} — {d}</li>' for t, n, d in nodes)
    data = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title, 'inLanguage': 'ko',
            'author': {'@type': 'Person', 'name': '안상선'},
            'about': [{'@type': 'DefinedTerm', 'name': n, 'description': d, 'additionalType': t} for t, n, d in nodes]}
    js = json.dumps(data, ensure_ascii=False, indent=1)
    return (f'<section id="kg"><h2>지식 색인</h2><ul class="kg">{li}</ul></section>'
            f'<section id="export"><h2>온톨로지·서지 꾸러미</h2><p class="lead">아래 JSON-LD를 복사해 다른 색인에 넣을 수 있습니다.</p>'
            f'<details><summary>꾸러미 보기</summary><pre>{html.escape(js)}</pre></details>'
            f'<script type="application/ld+json">{js}</script></section>')

NAV = [('index.html', '목차'), ('01_local.html', '1부 로컬로 그리기'), ('02_compare.html', '2부 2511과 2.1'),
       ('03_limits.html', '3부 로컬의 한계'), ('04_choose.html', '4부 언제 로컬, 언제 GPT'), ('practice/index.html', '실전 연습장')]
FOOT_SRC = ('<p>출처 · Qwen-Image-Edit-2511(Apache 2.0), Qwen-Image-2.1(Qwen Research License — 연구·평가 목적), ComfyUI. '
            '비교 그림 248장(2511 124장 + 2.1 124장)은 2026-12-12·12-17 회원님 서버(RTX 5060 Ti 16GB)에서 만든 실제 결과이며, '
            '그림 아래 설명은 실제 그림에 맞춰 적었습니다. 시간은 log 기록의 실측값이고, 메모리 막대의 “한꺼번에 올린다”는 단순화한 계산입니다. '
            '연습장의 판정 기준은 이 서버에서 본 결과를 바탕으로 한 예시값입니다.</p>')
LOGO = '드로잉 연구실 <i>· 로컬 그림편</i>'
LABEL = {'section': {'ways': '세 가지 길', 's1': '1단계', 's2': '2단계', 's3': '3단계', 's4': '4단계', 'map': '문제 지도', 'limits': '한계 10가지', 'desk': '주문서', 'order': '읽는 순서', 'flow': '전체 흐름', 'cast': '등장인물', 'src': '출처', 'sum': '정리'}}
KICK = {'index.html': '목차', '01_local.html': '1부 · 작화선생 + 박사', '02_compare.html': '2부 · 1:1 비교', '03_limits.html': '3부 · 한계', '04_choose.html': '4부 · 도구 고르기', 'practice/index.html': '마지막 장 · 실전 연습장'}
def page(fn, title, desc, body, nodes):
    pre = '../' if '/' in fn else ''
    order = [h for h, _ in NAV]; i = order.index(fn); nxt = order[i + 1] if i + 1 < len(order) else None
    ids = re.findall(r'<section id="([a-z0-9]+)"', body)
    links = ''.join(f'<a href="#{x}">{LABEL["section"][x]}</a>' for x in ids if x in LABEL['section'])
    links += ''.join(f'<a href="{pre}{h}">{t}</a>' for h, t in NAV if h != fn and h == 'index.html')
    if nxt: links += f'<a href="{pre}{nxt}">다음 →</a>'
    nav = f'<div id="prog"></div><nav class="top"><div class="row"><a class="logo" href="{pre}index.html">{LOGO}</a><div class="links">{links}</div></div></nav>'
    cv = {'index.html': 'cover_index', '01_local.html': 'cover_01', '02_compare.html': 'cover_02', '03_limits.html': 'cover_03', '04_choose.html': 'cover_04'}.get(fn)
    alt = {'cover_index': '밝은 연구실에서 박사가 모니터 두 대를 가리키고, 하루가 자판을 치며, 모아와 시아가 그림을 비교하고, 주판봇과 초파리가 지켜보는 픽셀 그림',
           'cover_01': '박사가 서버 랙을 열어 그래픽카드를 가리키고, 그 위에 세 가지 색 큐브가 떠 있으며, 하루가 빈 클립보드를 들고 보는 픽셀 그림',
           'cover_02': '모아가 거친 픽셀판과 매끈한 판의 하루 초상 두 장을 들고, 초파리가 돋보기로 비교하는 픽셀 그림',
           'cover_03': '시아가 같은 인물이 세 번 나온 그림, 잘린 인물, 빈 윤곽 그림을 경고 표시와 함께 게시판에 꽂고, 주판봇이 그림 뭉치를 들고 갸웃하는 픽셀 그림',
           'cover_04': '하루·시아·모아가 한 명 그림과 네 명 그림 카드를 서버 쪽 바구니와 구름 램프 쪽 바구니에 나눠 넣고, 박사가 카드를 들고 고민하는 픽셀 그림'}
    cover = f'<div class="cover"><div class="frame"><img class="art" src="{pre}assets/img/cover/{cv}.webp" width="1600" height="900" alt="{alt[cv]}"></div></div>' if cv else ''
    body = re.sub(r'<div class="cover">[^<]*</div>', '', body)
    m = re.match(r'\s*<h1>(.*?)</h1>\s*<p class="lead">(.*?)</p>', body, re.S)
    if m:
        hero = f'<header class="hero"><span class="kicker">{KICK[fn]}</span><h1>{m.group(1)}</h1><p class="lead">{m.group(2)}</p><p class="byline">{AUTHOR} · 2026-12-17 · v1.0</p></header>'
        body = hero + body[m.end():]
    og = f'{SITE}assets/og/{cv or "cover_index"}.jpg'
    doc = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — 드로잉 연구실 · 로컬 그림편</title><meta name="description" content="{desc}">
<meta name="ahnboat:skill" content="{SKILL}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{og}">
<link rel="stylesheet" href="{pre}assets/series.css"><link rel="stylesheet" href="{pre}assets/lab.css"></head><body>
{nav}{cover}<main class="wrap">{body}{kg_export(nodes, title)}</main>
<footer><div class="wrap"><p>{AUTHOR}</p>{FOOT_SRC}</div></footer>
<script>window.LAB={json.dumps(NUMS, ensure_ascii=False)};</script><script src="{pre}assets/panels.js"></script><script src="{pre}assets/credits.js" defer></script></body></html>'''
    os.makedirs(os.path.dirname(fn) or '.', exist_ok=True)
    open(fn, 'w', encoding='utf-8').write(doc)

def three(what, why, use, abbr):
    return f'''<section id="three"><div class="box teal"><h4>처음 오신 분께 — 이 페이지를 3줄로</h4><ol><li><b>무엇을</b> · {what}</li><li><b>왜 알아야 하나</b> · {why}</li><li><b>어디에 쓰나</b> · {use}</li></ol>
<p class="lead">명령어와 수식을 몰라도 끝까지 읽을 수 있습니다. 명령은 접는 상자에만 있습니다.</p><p class="gen-key" style="font-size:13px;color:#555;margin:.4em 0 1em">이 편의 그림 꼬리표 — <span style="background:#7c3aed;color:#fff;font:700 11px/1 system-ui,sans-serif;padding:3px 6px;border-radius:3px">LOCAL · Qwen 2511</span> Qwen-Image-Edit-2511로 만든 비교 그림 124장 · <span style="background:#0f766e;color:#fff;font:700 11px/1 system-ui,sans-serif;padding:3px 6px;border-radius:3px">LOCAL · Qwen 2.1</span> Qwen-Image-2.1로 만든 그림(같은 조건 124장, 참고 그림을 바꾼 보조 판 후보 248장, 시험 8장) · <span style="background:#1d4ed8;color:#fff;font:700 11px/1 system-ui,sans-serif;padding:3px 6px;border-radius:3px">GPT 이미지 API</span> 표지 5장. 로컬 그림은 모두 RTX 5060 Ti 16GB·ComfyUI에서 만들었습니다.</p><details><summary>낱말·약어 풀이</summary><ul>{''.join(f"<li><b>{a}</b> — {b}</li>" for a, b in abbr)}</ul></details></div></section>'''

ABBR = [('로컬', '인터넷 서비스 대신 내 컴퓨터에서 직접 돌리는 것'), ('엔진(모델)', '그림을 그리는 프로그램의 핵심 파일. 이 편에서는 2511과 2.1 두 가지'),
        ('2511', 'Qwen-Image-Edit-2511. 2025년 말에 나온 편집 모델, 상업용으로도 쓸 수 있음(Apache 2.0)'),
        ('2.1', 'Qwen-Image-2.1. 생성과 편집을 한 모델로 하는 새 모델, 연구·평가 목적에 한함'),
        ('ComfyUI', '그림 모델을 돌려 주는 무료 프로그램. 이 편에서는 화면 대신 명령 창에서 부탁만 보냄'),
        ('참고 그림', '인물의 생김새를 알려 주려고 함께 붙이는 그림. 설정 시트는 여러 방향 모습·색 견본을 한 장에 모은 그림'),
        ('시드', '같은 문장에서 어떤 그림이 나올지 정하는 번호. 시드가 같으면 같은 그림이 다시 나옴'),
        ('단계 수', '그림을 흐릿한 상태에서 또렷하게 다듬는 횟수'),
        ('그래픽 메모리(VRAM)', '그래픽카드 안의 작업대. 이 서버는 16GB'), ('1:1 비교', '문장·참고 그림·시드·크기를 모두 같게 두고 엔진 하나만 바꾼 비교')]

def build():
    S, C = S21, CNT
    # ============================================================ index
    body = f'''<div class="cover">표지 그림 준비 중 (16비트 픽셀아트)</div>
<h1>내 컴퓨터로 캐릭터 그리기 — 2511과 2.1을 1:1로 비교하고, 로컬의 한계를 정리합니다</h1>
<p class="lead">돈을 내지 않고 내 컴퓨터(RTX 5060 Ti 16GB)에서 연구실 캐릭터 그림을 만든 과정을 그대로 옮겼습니다. 같은 문장·같은 참고 그림·같은 시드로 두 엔진에 124장씩 부탁하고, 무엇이 좋아졌고 어디서 막히는지 정리합니다.</p>
{three('내 컴퓨터에서 그림 모델을 돌리는 원리와, 두 엔진을 같은 조건으로 비교하는 법', '로컬은 공짜지만 막히는 곳이 분명합니다. 막히는 곳을 알아야 로컬과 GPT 중 무엇을 쓸지 고를 수 있습니다', '연구실 해설 그림을 만들 때 어떤 장면은 로컬로, 어떤 장면은 GPT로 보낼지 정하는 데 씁니다', ABBR)}
<section id="order"><h2>읽는 순서와 시간</h2><div class="navgrid">
<a href="01_local.html"><b>1부 로컬로 그리기</b><br>창 두 개, 파일 세 개, 메모리 16GB · 15분</a>
<a href="02_compare.html"><b>2부 2511과 2.1 나란히 보기</b><br>124쌍 1:1 비교 · 20분</a>
<a href="03_limits.html"><b>3부 로컬의 한계 10가지</b><br>실제 그림으로 보는 막히는 곳 · 25분</a>
<a href="04_choose.html"><b>4부 언제 로컬, 언제 GPT</b><br>도구를 고르는 기준 · 10분</a>
<a href="practice/index.html"><b>실전 연습장</b><br>내 그림은 어디로 보낼까 · 10분</a></div></section>
<section id="flow"><h2>전체 흐름 — 1부부터 연습장까지 이어지는 순서</h2><div class="tblwrap"><table class="tbl"><tr><th>부</th><th>배우는 것</th><th>여기서 막히는 곳 → 다음 부</th></tr>
<tr><td>1부</td><td>로컬에서 그림이 나오는 원리</td><td>돌릴 수는 있는데, 새 엔진이 정말 더 나은지 모름 → 2부</td></tr>
<tr><td>2부</td><td>조건을 맞춘 1:1 비교</td><td>선은 좋아졌지만 이상한 그림도 많음 → 3부</td></tr>
<tr><td>3부</td><td>한계 10가지와 줄이는 법</td><td>그래서 어떤 그림을 어디로 보내나 → 4부</td></tr>
<tr><td>4부</td><td>로컬과 GPT 고르기</td><td>직접 골라 봐야 익숙해짐 → 연습장</td></tr></table></div></section>
<section id="cast"><h2>등장인물</h2>{talk3([('박사','설명','연구실 책임자. 이번 편에서는 <b>기계 쪽</b>, 실제로 어떻게 돌아가는지를 맡습니다.'),('작화선생','기쁨','그림 선생님. <b>그림 쪽</b>, 결과 그림에서 무엇이 좋고 어색한지를 맡습니다.'),('하루','반짝','조수. 여러분 대신 “그게 무슨 뜻이에요?”를 묻습니다.'),('주판봇','반짝','결과부터 서두르다 자주 틀립니다. 주판알 세기는 1등.'),('초파리','생각','원리부터 의심하고 실험으로 확인합니다. 한마디가 짧고 정확합니다.'),('X1','보통','평가단(X1·X2·X3). 2부에서 두 엔진을 채점합니다.')])}</section>
<section id="src"><h2>원리와 출처</h2><ul>
<li>두 엔진: Qwen-Image-Edit-2511(Apache 2.0), Qwen-Image-2.1(Qwen Research License, 연구·평가 목적에 한함). Qwen-Image-2.0은 API로만 공개되어 로컬 비교에서 뺐습니다.</li>
<li>비교 자료: 드로잉 연구실 13편 그림 124장을 2026-12-12 2511로 만든 기록(문장·참고 그림·시드)을 그대로 2.1에 다시 넣어 2026-12-17 만들었습니다. 짝 목록은 저장소 <code>data/pairs_124.csv</code>.</li>
<li>이 편은 학술 주장을 하지 않습니다. “이 서버, 이 조건에서는 이렇게 나왔다”만 전합니다.</li></ul></section>'''
    page('index.html', '내 컴퓨터로 캐릭터 그리기 — 로컬 그림편 목차', '2511과 2.1을 같은 조건으로 124쌍 비교하고 로컬 그림의 한계 10가지를 정리한 해설', body,
         [('Concept', '로컬 그림 생성', '인터넷 서비스 대신 내 컴퓨터에서 그림 모델을 돌림'), ('Method', '1:1 비교', '엔진 하나만 바꾸고 나머지 조건을 고정'),
          ('Application', '도구 고르기', '장면마다 로컬과 GPT 중 하나를 고름'), ('OpenQuestion', '설정 시트 베끼기', '참고 시트를 붙이면 엔진마다 다른 방식으로 따라 그림')])

    # ============================================================ 1부
    QN[0] = 0
    mem_panel = f'''<div class="panel" id="p-mem"><div class="ttl">실험 · 16GB 작업대에 파일 올려 보기</div>
<div class="ctrl env"><span>환경: 그래픽 메모리 <b>16GB</b> (RTX 5060 Ti)</span></div>
<div class="ctrl me"><label><input type="checkbox" name="unet" checked> 그림 모델 {GBs['unet']}GB</label><label><input type="checkbox" name="clip" checked> 글 이해 모델 {GBs['clip']}GB</label><label><input type="checkbox" name="vae" checked> 색 되살리기 {GBs['vae']}GB</label></div>
<div class="readout" id="mem-out"></div></div>'''
    s1 = step(1, '창 두 개로 나눠 일한다', ['방법: 서버 창 + 부탁 창', '일상: 주방과 주문서'],
        '<p>그림 모델은 한 번 불러오는 데 1~2분이 걸립니다. 그림을 부탁할 때마다 모델을 새로 불러오면 매번 기다려야 합니다.</p><p>그래서 모델을 켜 두는 <b>서버 창</b>(ComfyUI)과 부탁만 보내는 <b>부탁 창</b>(qwen_local.py)을 나눕니다. <b>쉽게 말하면</b> 주방은 불을 켜 두고, 주문서만 계속 넣는 방식입니다.</p>',
        '<p>식당 주방은 영업 내내 불을 켜 둡니다. 손님마다 가스를 새로 켜지 않습니다.</p>',
        '<p>124장을 부탁하면 첫 장만 모델을 올리느라 늦고, 나머지는 장당 평균 45초 안팎으로 나옵니다.</p>',
        [('박사','그림 한 장 부탁할 때마다 모델을 새로 불러오면 124장에 얼마나 걸릴까요?'),('주판봇','장당 1분이니 두 시간이면 됩니다!'),('초파리','불러오는 시간도 넣어 봐야죠. 서버를 켜 두는 것과 비교해 봐요.'),('하루',f'켜 둔 서버로 124장을 돌렸더니 {S["total"]}분 걸렸어요. 장마다 불러왔다면 1~2분씩 더 붙었을 거예요.')],
        '', f'<p>① 서버 창은 모델을 들고 기다리고, 부탁 창은 문장·참고 그림·시드만 보냅니다. ② 그래서 첫 장 뒤로는 그리는 시간만 듭니다. ③ 작업 요령: 서버 창은 끄지 말고, 부탁 창만 여러 번 쓰세요.</p>',
        '“서버를 켜 두면 그림이 더 좋아진다”는 설명을 AI가 했다면 맞을까요?', '<p>아닙니다. 서버를 켜 두면 <b>기다리는 시간</b>만 줄어듭니다. 그림 품질은 엔진·문장·참고 그림·단계 수로 정해집니다.</p>',
        '<p>“1~2분”은 이 서버에서 본 대략의 값입니다. 처음 켤 때는 디스크 속도에 따라 더 걸릴 수 있습니다.</p>',
        quiz('서버 창(ComfyUI)을 켜 두는 까닭으로 맞는 것은?', ['그림 품질이 좋아지므로', '모델을 매번 새로 불러오지 않으려고', '인터넷에 연결하려고'], 1, '모델을 한 번만 올려 두면 다음 부탁부터는 그리는 시간만 듭니다.'))
    s2 = step(2, '파일 세 개가 한 장을 나눠 만든다', ['구성: 그림·글 이해·색 되살리기', '일상: 통역·화가·인화'],
        '<p>“하루가 웃는다”라는 문장만으로는 그림을 그릴 수 없습니다. 문장을 숫자로 바꾸는 쪽, 숫자로 그림을 다듬는 쪽, 다듬은 결과를 눈에 보이는 색으로 바꾸는 쪽이 따로 있어야 합니다.</p><p>그래서 2.1은 <b>글 이해 모델</b>(Qwen3-VL 8B), <b>그림 모델</b>, <b>색 되살리기</b>(VAE) 세 파일로 움직입니다. <b>쉽게 말하면</b> 통역사·화가·인화소가 한 팀입니다.</p>',
        '<p>외국 화가에게 그림을 맡기면 통역이 주문을 옮기고, 화가가 그리고, 인화소가 사진으로 뽑아 줍니다.</p>',
        '<p>참고 그림도 글 이해 모델이 먼저 읽습니다. 그래서 참고 그림이 1장 늘면 한 장에 13~14초가 더 걸립니다(3부 한계 9).</p>',
        [('박사','세 파일 중 하나가 빠지면 어떻게 될까요?'),('주판봇','그림 모델만 있으면 그림은 나오죠!'),('초파리','파일 크기를 확인하고 하나씩 빼 보죠.'),('하루','색 되살리기 파일이 빠졌을 때는 서버가 아예 시작을 못 했어요. 셋 다 있어야 해요.')],
        '', '<p>① 글 이해 모델이 문장과 참고 그림을 숫자로 바꿉니다. ② 그림 모델이 그 숫자를 보고 25단계에 걸쳐 그림을 다듬습니다. ③ 색 되살리기가 결과를 PNG로 바꿉니다. 작업 요령: 받은 파일은 크기(바이트)로 확인하세요.</p>',
        '설치 안내를 AI에게 물었더니 “2511 폴더에 2.1 파일만 넣으면 된다”고 했습니다. 그대로 해도 될까요?', '<p>안 됩니다. 2.1은 글 이해 모델과 색 되살리기 파일도 2511과 다릅니다. 실제로 이 서버에서는 2.1을 별도 폴더·별도 환경에 설치했습니다(단계 4).</p>',
        '<p>세 역할 나누기는 단순하게 본 설명입니다. 실제 모델 안에서는 더 잘게 나뉩니다.</p>',
        quiz('참고 그림을 붙이면 시간이 더 드는 까닭은?', ['그림 모델이 커지므로', '글 이해 모델이 참고 그림도 읽어야 하므로', '인터넷에서 그림을 받아 오므로'], 1, '참고 그림도 글 이해 모델이 숫자로 바꿔야 해서 한 장마다 시간이 붙습니다.'))
    formula3 = f'''<div class="box"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4>
{talk([('하루','파일을 다 더하면 16GB를 넘는데 어떻게 돌아가요?')])}
<p><b>말로 하면</b> 작업대에 동시에 올린 파일 크기의 합이 16GB 안이어야 합니다.</p>
<p><b>숫자로 한 번 해 보기</b><br>① {GBs['unet']} + {GBs['clip']} + {GBs['vae']} = {GBsum}GB<br>② {GBsum} − 16 = {round(GBsum-16,2)}GB 넘침<br>③ 글 이해 모델({GBs['clip']}GB)을 쓰고 내리면 {round(GBs['unet']+GBs['vae'],2)}GB → 16GB 안</p>
<p><b>학교 수학으로 보면</b> 부등식: 올린 파일 합 ≤ 16</p>
{talk([('하루','한꺼번에가 아니라 번갈아 올리니까 되는 거군요.')])}</div>'''
    s3 = step(3, '16GB 작업대에 번갈아 올린다', ['설정: 그래픽 메모리 16GB', '일상: 좁은 책상'],
        '<p>그래픽 메모리는 그림을 그리는 작업대입니다. 파일을 모두 한꺼번에 올리면 작업대를 넘칩니다.</p><p>그래서 ComfyUI는 글 이해 모델로 문장을 바꾼 뒤 내리고, 그림 모델을 올립니다. <b>쉽게 말하면</b> 좁은 책상에서 사전을 보고 덮은 뒤 도화지를 펴는 방식입니다.</p>',
        '<p>좁은 책상에서는 사전과 도화지를 번갈아 펼칩니다.</p>', '<p>같은 까닭으로 2511 서버와 2.1 서버를 <b>동시에</b> 켜면 작업대가 부족합니다. 하나를 끄고 다른 하나를 켭니다.</p>',
        [('박사','세 파일을 다 올리면 16GB에 들어갈까요?'),('주판봇','다 합쳐도 16GB 안쪽일 겁니다!'),('초파리','아래 실험판에서 체크를 켜고 꺼 봐요.'),('하루',f'셋 다 켜면 {GBsum}GB라 넘쳐요. 글 이해 모델을 빼면 들어가요.')],
        mem_panel, f'<p>① 세 파일 합은 {GBsum}GB로 16GB를 넘습니다. ② 그래서 번갈아 올립니다. ③ 작업 요령: 다른 그래픽 프로그램과 서버 두 개를 동시에 켜지 마세요.</p>',
        '“16GB가 부족하니 이 모델은 못 돌린다”는 AI 답은 맞을까요?', '<p>틀립니다. 한꺼번에 올리지 않고 번갈아 올리면 돌아갑니다. 실제로 이 서버에서 124장이 모두 오류 없이 나왔습니다.</p>',
        '<p>메모리 계산은 파일 크기만 더한 단순 계산입니다. 실제로는 계산 중 쓰는 메모리가 더 붙습니다.</p>',
        quiz('파일 합이 16GB를 넘는데도 그림이 나온 까닭은?', ['파일이 압축돼서', '번갈아 올려서', '그래픽카드가 메모리를 늘려서'], 1, '글 이해 모델을 쓰고 내린 뒤 그림 모델을 올립니다.'), formula3)
    s4 = step(4, '옛 방은 두고 새 방을 하나 더 만든다', ['방법: 폴더·환경·포트 따로', '일상: 이사 대신 방 하나 더'],
        '<p>2.1을 기존 2511 폴더에 덮어 설치하면, 상업용으로 쓸 수 있는 2511 환경이 망가질 수 있습니다.</p><p>그래서 폴더(<code>ComfyUI_21</code>), 가상환경(<code>comfyui21</code>), 포트(8189)를 모두 따로 둡니다. <b>쉽게 말하면</b> 살던 방은 그대로 두고 옆방을 하나 더 꾸미는 것입니다.</p>',
        '<p>새 가구를 들일 때 살던 방을 비우지 않고 옆방에 둡니다.</p>', '<p>부탁 창에서 <code>--engine 2.1</code>을 붙이면 8189로, <code>--engine 2511</code>이면 8188로 부탁이 갑니다.</p>',
        [('박사','같은 폴더에 설치하면 무엇이 문제일까요?'),('주판봇','파일만 추가하는 거라 문제없어요!'),('초파리','두 엔진이 서로 다른 부품을 쓰는지 먼저 봐요.'),('하루','2.1은 글 이해 모델·색 되살리기·노드가 다 달라서 따로 둔 게 맞았어요.')],
        '', '<p>① 두 환경을 나누면 하나가 고장 나도 다른 하나는 그대로입니다. ② 포트 번호로 어느 서버에 부탁할지 고릅니다. ③ 작업 요령: 상업용 그림은 2511 방에서만 만드세요(라이선스, 3부 한계 10).</p><details><summary>설치 명령 보기 (cmd)</summary><pre>conda activate D:\\users\\mrobo\\comfyui21\ncd /d I:\\AI\\ComfyUI_21\npython main.py --listen 127.0.0.1 --port 8189</pre></details>',
        'AI가 “설치가 끝났다”고 말했습니다. 무엇으로 확인할까요?', '<p>파일 크기(바이트)와 실제 그림 한 장으로 확인합니다. 이 서버에서는 고양이 그림 1장과 편집 1장으로 확인했습니다.</p>',
        '<p>경로·포트는 이 서버의 값입니다. 다른 컴퓨터에서는 바꿔 쓰세요.</p>',
        quiz('2.1을 새 폴더에 따로 설치한 가장 큰 까닭은?', ['더 빨라지므로', '상업용 2511 환경을 지키려고', '파일 크기가 작아서'], 1, '2511은 상업용으로 쓸 수 있으므로 망가지지 않게 따로 둡니다.'))
    body = f'''<div class="cover">표지 그림 준비 중</div><h1>1부 · 로컬로 그리기</h1><p class="lead">창 두 개, 파일 세 개, 작업대 16GB. 내 컴퓨터에서 그림 한 장이 나오기까지.</p>
{three('내 컴퓨터에서 그림 모델이 돌아가는 구조', '구조를 알아야 느리거나 멈출 때 어디를 볼지 압니다', '서버 설치·실행·고장 대처', ABBR)}
<section id="task"><h2>오늘의 과제</h2>{talk([('박사','오늘은 돈을 내지 않고 이 서버에서 하루를 그려 봅니다.'),('주판봇','프로그램 깔고 버튼만 누르면 끝이죠!'),('초파리','무엇이 어디서 돌아가는지부터 봐요.'),('하루','창 두 개 → 파일 세 개 → 작업대 → 새 방, 이 순서로 가요.')])}</section>
{s1}{s2}{s3}{s4}
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>단계</th><th>한 줄</th><th>작업 요령</th></tr>
<tr><td>1</td><td>서버는 켜 두고 부탁만 보낸다</td><td>서버 창을 끄지 않기</td></tr><tr><td>2</td><td>파일 세 개가 한 팀</td><td>크기로 받기 확인</td></tr>
<tr><td>3</td><td>16GB에 번갈아 올림 (파일 합 {GBsum}GB)</td><td>서버 두 개 동시 실행 금지</td></tr><tr><td>4</td><td>새 엔진은 옆방에</td><td>포트로 엔진 고르기</td></tr></table></div>
{talk([('박사','돌릴 수는 있게 됐습니다. 그런데 2.1이 2511보다 정말 나을까요?'),('초파리','조건을 똑같이 맞춰서 비교해 봐야죠. <a href="02_compare.html">2부로</a>')])}</section>'''
    page('01_local.html', '1부 · 로컬로 그리기', '서버 창과 부탁 창, 파일 세 개, 16GB 작업대, 새 환경을 따로 두는 까닭', body,
         [('Concept', '서버와 부탁 창', '모델을 켜 두고 부탁만 보냄'), ('Concept', '그래픽 메모리', '그림 작업대, 16GB'), ('Method', '번갈아 올리기', '글 이해 모델을 쓰고 내린 뒤 그림 모델을 올림'),
          ('Application', '별도 환경 설치', '폴더·가상환경·포트 분리'), ('Analogy', '통역·화가·인화소', '세 파일의 역할')])

    # ============================================================ 2부
    QN[0] = 0
    rows = [dict(k=j['key'], a=j['alt'], p=j['part'], l=[t for t, ks in LIM.items() if j['key'] in ks],
                 t25=T25[j['key']][0], t21=T21[j['key']][0]) for j in JOBS]
    gal = f'''<div class="panel" id="p-gal"><div class="ttl">실험 · 124쌍 넘겨 보기 (왼쪽 2511, 오른쪽 2.1)</div>
<div class="ctrl me"><label>보기 <select name="f"><option value="all">전체 124쌍</option><option value="sheet">2.1 같은 인물 여러 번 ({C['sheet']})</option><option value="cut_float">2.1 몸이 잘려 떠 있음 ({C['cut_float']})</option><option value="prop_drop">2.1 소품·기호 빠짐 ({C['prop_drop']})</option><option value="face_color">2.1 얼굴색 이상 ({C['face_color']})</option><option value="color_swatch">2.1 색 견본까지 베낌 ({C['color_swatch']})</option><option value="clean">2.1 위 문제 없음</option></select></label>
<label>인물 <select name="c"><option value="">모두</option><option value="haru">하루</option><option value="moa">모아</option><option value="sia">시아</option><option value="doctor">박사</option></select></label></div>
<div class="readout" id="gal-out"></div><div class="gallery" id="gal"></div></div>
<script>window.PAIRS={json.dumps(rows, ensure_ascii=False)};window.REFS={json.dumps({j['key']: j['refs'][0].split('/')[-1].split('_')[0] for j in JOBS})};</script>'''
    clean = 124 - len({k for ks in LIM.values() for k in ks})
    s1 = step(1, '엔진 하나만 바꿔야 비교가 된다', ['방법: 1:1 비교', '고정: 문장·참고 그림·시드·크기'],
        '<p>두 엔진을 비교하는데 문장이나 참고 그림까지 바꾸면, 결과가 달라진 까닭이 엔진 때문인지 다른 것 때문인지 알 수 없습니다.</p><p>그래서 2511로 만든 124장의 기록(문장·참고 그림 7장·시드·요청 크기)을 <b>한 글자도 바꾸지 않고</b> 2.1에 다시 넣었습니다. <b>쉽게 말하면</b> 같은 재료·같은 레시피로 오븐만 바꿔 굽는 것입니다.</p>',
        '<p>오븐 두 대를 비교할 때 반죽과 굽는 시간을 똑같이 맞춥니다.</p>', '<p>이 연구실도 처음에는 참고 그림과 문장까지 바꾼 판을 만들었습니다. 그 판은 1:1 비교가 아니라서 보조 자료(<code>qwen21_altref</code>)로만 남겼습니다.</p>',
        [('모아','2511 그림이 픽셀처럼 깨졌는데, 2.1은 깨끗해요. 엔진이 좋아진 거죠?'),('주판봇','당연히 새 엔진 덕분입니다!'),('초파리','참고 그림이 같았는지부터 확인해요. 다르면 엔진 덕인지 알 수 없어요.'),('모아','이번 124쌍은 문장 124줄, 참고 그림 7장, 시드가 모두 같아요. 바뀐 건 엔진 하나뿐이에요.')],
        '', '<p>① 조건을 고정하면 달라진 점을 엔진 탓으로 돌릴 수 있습니다. ② 단, 단계 수(4 대 25)와 출력 크기(1024×1536 대 832×1216)는 엔진마다 정해진 설정이라 맞추지 못했습니다. ③ 작업 요령: 비교 전에 “무엇을 고정했나” 표부터 쓰세요.</p><div class="tblwrap"><table class="tbl"><tr><th>조건</th><th>2511</th><th>2.1</th></tr><tr><td>문장·참고 그림·시드</td><td colspan="2">같음 (124줄)</td></tr><tr><td>요청 크기</td><td colspan="2">1024×1536</td></tr><tr><td>실제 출력</td><td>1024×1536</td><td>832×1216</td></tr><tr><td>단계 수</td><td>4 (빠른 LoRA)</td><td>25</td></tr></table></div>',
        'AI가 두 엔진 비교표를 만들어 “2.1이 30% 낫다”고 했습니다. 무엇부터 물어야 할까요?', '<p>“무엇을 고정했나요?”입니다. 문장·참고 그림·시드가 달랐다면 그 30%는 엔진 차이가 아닐 수 있습니다.</p>',
        '<p>한 서버·한 번의 실행 결과입니다. 시드를 바꾸면 결과가 달라질 수 있습니다(3부 한계 8).</p>',
        quiz('1:1 비교에서 반드시 같게 두어야 하는 것이 아닌 것은?', ['문장', '참고 그림', '엔진'], 2, '엔진이 비교 대상이므로 엔진만 바꿉니다.'))
    s2 = step(2, '124쌍을 직접 넘겨 본다', ['자료: 실제 결과 248장', '보기: 한계 종류별'],
        '<p>“2.1이 더 낫다”는 한 줄 결론은 그림 몇 장만 보고 내리기 쉽습니다.</p><p>그래서 124쌍 전부를 놓고, 문제가 보이는 그림을 종류별로 나눴습니다. <b>쉽게 말하면</b> 시험지를 다 채점한 뒤 틀린 유형을 모으는 것입니다.</p>',
        '<p>시험 한 문제만 보고 실력을 판단하지 않습니다.</p>', '<p>그림을 고를 때도 “이상한 그림이 몇 장 중 몇 장인가”를 세어 두면 다음 꾸러미에서 무엇을 고칠지 보입니다.</p>',
        [('모아','몇 장만 봐도 2.1이 깨끗해 보이는데요.'),('주판봇','그럼 2.1로 다 바꾸면 되겠네요!'),('초파리','아래 실험판에서 “같은 인물 여러 번”을 골라 봐요.'),('모아',f'124쌍 중 {C["sheet"]}쌍에서 2.1이 같은 인물을 여러 번 그렸어요. 2511은 그런 일이 거의 없었고요.')],
        gal, f'<p>① 2.1은 픽셀 계단 테두리가 사라졌지만, 같은 인물 여러 번({C["sheet"]}쌍)·몸 잘림({C["cut_float"]}쌍)·소품 빠짐({C["prop_drop"]}쌍)이 생겼습니다. ② 이 셋 중 하나도 없는 2.1 그림은 {clean}장입니다. ③ 작업 요령: 꾸러미마다 문제 유형을 세어 두세요.</p>',
        '“2.1 그림이 다 깨끗하다”는 요약을 AI가 썼다면?', f'<p>깨끗한 것은 <b>선</b>입니다. 그림 구성까지 보면 {124-clean}쌍에 문제가 있습니다. 무엇이 깨끗한지 기준을 나눠 물어야 합니다.</p>',
        '<p>문제 분류는 이 연구실이 눈으로 본 결과입니다. 경계가 애매한 그림은 한 유형에만 넣었습니다(색 견본 2장은 “여러 번”에도 함께 넣음).</p>',
        quiz(f'2.1에서 가장 많이 나온 문제는?', ['소품이 빠짐', '같은 인물을 여러 번 그림', '얼굴색 이상'], 1, f'{C["sheet"]}쌍으로 가장 많았습니다.'))
    sc = [('X1', 2, 4, 3, '“선은 2.1, 지시 따르기는 2511.”'), ('X2', 2, 4, 2, '“2.1은 시트를 붙이면 배치를 베껴요.”'), ('X3', 3, 4, 3, '“픽셀 계단이 없어진 건 확실히 좋아요.”')]
    sc25 = [('X1', 4, 1, 4), ('X2', 4, 2, 4), ('X3', 4, 1, 3)]
    tot21 = sum(a + b + c for _, a, b, c, _ in sc); tot25 = sum(a + b + c for _, a, b, c in sc25)
    score = '<div class="tblwrap"><table class="tbl"><tr><th>평가단</th><th>엔진</th><th>지시 따르기(구도·인물 수)</th><th>그림 품질(선·테두리)</th><th>고정값(머리·안경)</th><th>한 줄 평</th></tr>' + \
        ''.join(f'<tr><td>{n}</td><td>2511</td><td>{a}</td><td>{b}</td><td>{c}</td><td rowspan="2">{t}</td></tr><tr><td></td><td>2.1</td><td>{x}</td><td>{y}</td><td>{z}</td></tr>'
                for (n, a, b, c), (_, x, y, z, t) in zip(sc25, sc)) + f'<tr><th colspan="2">합계 (45점 만점)</th><th colspan="4">2511 {tot25}점 · 2.1 {tot21}점</th></tr></table></div>'
    s3 = step(3, '좋아진 곳과 나빠진 곳을 나눠 채점한다', ['평가: X1·X2·X3', '항목: 지시·품질·고정값'],
        '<p>한 줄 점수 하나로는 “어디가 좋아지고 어디가 나빠졌나”가 보이지 않습니다.</p><p>그래서 평가단이 세 항목을 따로 매겼습니다(각 5점, 124쌍 전체를 보고 매긴 예시 점수). <b>쉽게 말하면</b> 성적표를 과목별로 받는 것입니다.</p>',
        '<p>총점이 같아도 수학과 국어 점수가 반대인 두 학생은 다른 공부가 필요합니다.</p>', '<p>그림 도구도 “선이 좋은 도구”와 “지시를 잘 따르는 도구”가 다릅니다. 장면에 따라 고릅니다(4부).</p>',
        [('X1','총점만 보면 비슷한데요?'),('주판봇','그럼 아무거나 써도 되겠네요!'),('초파리','항목별로 갈라 보면 반대예요.'),('모아','2511은 지시 따르기가, 2.1은 그림 품질이 높아요.')],
        score, f'<p>① 총점은 2511 {tot25}점, 2.1 {tot21}점으로 비슷합니다. ② 항목은 반대입니다. 2511은 구도·인물 수를 잘 지키고, 2.1은 선과 테두리가 깨끗합니다. ③ 작업 요령: 설정 시트를 붙이지 않으면 2.1의 약점(여러 번 그림)이 줄어듭니다(3부 한계 1).</p>',
        '“총점이 비슷하니 두 엔진은 같다”는 AI 결론은?', '<p>틀립니다. 항목별로 강점이 반대입니다. 무엇에 쓸지에 따라 답이 달라집니다.</p>',
        '<p>점수는 평가단이 매긴 <b>예시값</b>입니다. 사람마다 다를 수 있습니다.</p>',
        quiz('2.1이 2511보다 확실히 나은 항목은?', ['지시 따르기', '그림 품질(선·테두리)', '둘 다'], 1, '픽셀 계단 테두리가 사라지고 선이 깨끗해졌습니다.'))
    s4 = step(4, '시간도 같은 조건으로 잰다', ['자료: 실행 기록 248줄', '비교: 장당 초'],
        '<p>단계 수가 6배 넘게 많으면 6배 느릴 것 같지만, 엔진 구조가 다르면 그렇지 않을 수 있습니다.</p><p>그래서 두 엔진의 실행 기록(log)에서 장당 걸린 초를 그대로 비교했습니다. <b>쉽게 말하면</b> 예상 대신 초시계로 잽니다.</p>',
        '<p>버스 정류장 수만 보고 도착 시간을 짐작하면 틀리기 쉽습니다.</p>', '<p>꾸러미 크기를 정할 때 이 값을 씁니다. 124장이면 이 서버에서 약 한 시간 반입니다.</p>',
        [('박사','단계가 4에서 25로 늘었는데, 시간은 얼마나 늘었을까요?'),('주판봇','6배요! 다섯 시간은 걸려요.'),('초파리','기록을 열어서 평균을 내 봐요.'),('하루',f'2511 평균 {S25["mean"]}초, 2.1 평균 {S21["mean"]}초예요. 오히려 2.1이 조금 빨라요.')],
        f'''<div class="tblwrap"><table class="tbl"><tr><th></th><th>2511 (4단계)</th><th>2.1 (25단계)</th></tr>
<tr><td>장당 평균</td><td>{S25["mean"]}초</td><td>{S21["mean"]}초</td></tr><tr><td>가장 빠름 · 느림</td><td>{S25["mn"]} · {S25["mx"]}초</td><td>{S21["mn"]} · {S21["mx"]}초</td></tr>
<tr><td>참고 그림 1장 ({S21["n1"]}장)</td><td>{S25["one"]}초</td><td>{S21["one"]}초</td></tr><tr><td>참고 그림 2장 ({S21["n2"]}장)</td><td>{S25["two"]}초</td><td>{S21["two"]}초</td></tr>
<tr><td>124장 전체</td><td>{S25["total"]}분</td><td>{S21["total"]}분</td></tr></table></div>''',
        f'<p>① 단계 수가 많아도 장당 시간은 비슷합니다. ② 시간을 크게 바꾸는 것은 참고 그림 수입니다(1장 → 2장이면 2.1에서 {round(S21["two"]-S21["one"],1)}초 더). ③ 작업 요령: 참고 그림은 꼭 필요한 만큼만 붙이세요.</p>',
        '“단계가 많으니 2.1은 느리다”는 설명을 AI가 했다면?', '<p>이 서버 기록과 맞지 않습니다. 단계 수 하나로 속도를 짐작하지 말고 기록을 보세요.</p>',
        '<p>이 서버(RTX 5060 Ti 16GB)의 기록입니다. 2511은 빠른 LoRA를 쓴 값이고, 2.1은 압축(int8) 모델을 쓴 값입니다.</p>',
        quiz('이 서버에서 장당 시간을 가장 크게 바꾼 것은?', ['단계 수', '참고 그림 수', '파일 이름'], 1, f'참고 그림이 1장에서 2장으로 늘면 약 {round(S21["two"]-S21["one"])}초 더 걸렸습니다.'))
    body = f'''<div class="cover">표지 그림 준비 중</div><h1>2부 · 2511과 2.1 나란히 보기</h1><p class="lead">같은 문장, 같은 참고 그림, 같은 시드. 엔진만 바꿔 124쌍을 만들었습니다.</p>
{three('두 엔진을 같은 조건으로 비교하는 법과 그 결과', '조건이 다르면 “좋아졌다”는 결론을 믿을 수 없습니다', '새 모델이 나올 때마다 내 그림으로 직접 비교할 때', ABBR)}
<section id="task"><h2>오늘의 과제</h2>{talk([('박사','2.1이 2511보다 낫다는 말, 우리 그림으로 확인해 봅시다.'),('주판봇','새 버전이니 무조건 낫죠!'),('초파리','조건부터 맞춰요. 엔진만 다르게.'),('모아','13편 그림 124장을 그대로 다시 만들어 볼게요.')])}</section>
{s1}{s2}{s3}{s4}
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>단계</th><th>한 줄</th><th>작업 요령</th></tr>
<tr><td>1</td><td>엔진 하나만 바꾼다</td><td>고정 조건 표부터</td></tr><tr><td>2</td><td>124쌍을 다 보고 문제를 센다</td><td>유형별로 세기</td></tr>
<tr><td>3</td><td>항목별로 채점하면 강점이 반대</td><td>용도에 따라 고르기</td></tr><tr><td>4</td><td>시간은 비슷, 참고 그림 수가 좌우</td><td>참고 그림은 필요한 만큼</td></tr></table></div>
{talk([('박사','선은 좋아졌는데, 이상한 그림도 꽤 나왔습니다. 왜 그럴까요?'),('시아','한계를 하나씩 모아 볼게요. <a href="03_limits.html">3부로</a>')])}</section>'''
    page('02_compare.html', '2부 · 2511과 2.1 나란히 보기', '같은 문장·참고 그림·시드로 만든 124쌍 1:1 비교와 평가단 채점, 실행 시간', body,
         [('Method', '1:1 비교', '엔진만 바꾸고 문장·참고 그림·시드 고정'), ('Concept', '시드', '같으면 같은 그림이 다시 나오는 번호'),
          ('Application', '실행 기록 비교', 'log의 장당 초로 속도 비교'), ('OpenQuestion', '단계 수와 속도', '엔진 구조가 다르면 단계 수로 속도를 짐작할 수 없음')])

    # ============================================================ 3부
    QN[0] = 0
    def L(no, title, what, case_html, why, fix, q=None):
        return f'<div class="limitcard" id="l{no}"><h3>한계 {no} · {title}</h3><p><b>무엇이 일어났나</b> {what}</p>{case_html}<p><b>왜 생기나</b> {why}</p><p><b>어떻게 줄이나</b> {fix}</p>{q or ""}</div>'
    def ex(ks): return ', '.join(ks[:6]) + (' 등' if len(ks) > 6 else '')
    tpanel = f'''<div class="panel" id="p-time"><div class="ttl">실험 · 꾸러미 시간 미리 재기</div>
<div class="ctrl env"><label>엔진 <select name="e"><option value="21">2.1</option><option value="25">2511</option></select></label></div>
<div class="ctrl me"><label>장수 <input type="number" name="n" value="40" min="1" max="500"></label><label>참고 그림 <select name="r"><option value="1">1장</option><option value="2" selected>2장</option></select></label><label>후보 <select name="v"><option>1</option><option selected>2</option><option>3</option></select></label></div>
<div class="readout" id="time-out"></div></div>'''
    cards = ''.join([
        L(1, '참고 시트를 따라 그린다', f'2511은 설정 시트의 <b>픽셀 화풍</b>을 따라 거의 124장 모두 테두리가 계단처럼 깨졌고, 박사 장면에서는 꼬마 그림까지 따라 나왔습니다. 2.1은 시트의 <b>배치</b>를 따라 같은 인물을 여러 번 그렸습니다({C["sheet"]}쌍). m1_2a·d9_3b는 색 견본까지 그렸습니다.',
          big2('m1_2a', '', 'm1_2a — 2511은 픽셀 테두리, 2.1은 여러 방향 모습과 색 견본이 들어간 설정 시트가 됨') + big2('m2_3a', '', 'm2_3a — 2511은 박사 꼬마 그림 3개가 함께 나옴, 2.1은 한 명'),
          '로컬 모델은 참고 그림을 “생김새 힌트”로만 쓰지 못하고 그림 전체를 닮게 만드는 쪽으로 기웁니다. 엔진마다 따라 하는 부분(화풍 또는 배치)이 다릅니다.',
          '설정 시트 대신 인물 한 명만 그려진 깨끗한 전신 그림을 참고로 씁니다. 이 연구실은 그래서 로컬 전용 참고 그림(전신·바스트)을 따로 만들었습니다.'),
        L(2, '구도가 바뀐다', '문장에는 바스트·얼굴 구도가 많았는데, 2.1은 전신으로 그린 그림이 많았습니다.', big2('m1_3a', '', 'm1_3a — 2511은 가슴 위, 2.1은 전신'),
          '참고 그림이 전신이면 2.1은 구도 지시보다 참고 그림의 구도를 따르는 경향을 보였습니다.', '전신을 먼저 만들고, 그 그림 한 장만 붙여 “구도만 바꾸기”로 바스트·얼굴을 만듭니다. 크기는 1024×1024.'),
        L(3, '몸이 잘려 떠 있다', f'허리 아래나 다리가 잘린 채 빈 바탕에 떠 있는 그림이 {C["cut_float"]}쌍 나왔습니다({ex(LIM["cut_float"])}).', big2('m3_1a', '', 'm3_1a — 2.1은 상반신이 잘린 채 떠 있음'),
          '구도 지시와 참고 그림의 전신 모습이 부딪쳐, 둘을 섞은 어중간한 자르기가 나옵니다.', '구도를 숫자로 적습니다(“정수리부터 가슴 가운데까지”). 후보를 2~3장 뽑아 고릅니다.'),
        L(4, '소품과 기호를 빠뜨린다', f'과자·책상·목도리·눈물 같은 소품과 기호가 빠진 그림이 {C["prop_drop"]}쌍 나왔습니다({ex(LIM["prop_drop"])}).', big2('m6_3a', '', 'm6_3a — 2511은 목도리와 눈물, 2.1은 둘 다 없음'),
          '인물 생김새를 맞추는 데 힘이 쏠리면 문장 뒤쪽의 작은 지시가 약해집니다.', '소품은 문장 앞쪽 다섯 줄 안에 넣고, 한 그림에 소품은 하나만 둡니다.'),
        L(5, '표정과 얼굴색이 흔들린다', f'외치는 표정이 찡그림 정도로 약해지고(m6_2a), 얼굴색이 어둡게 나온 그림이 {C["face_color"]}쌍 있었습니다({ex(LIM["face_color"])}).', big2('m6_2a', '', 'm6_2a — 2511은 크게 외침, 2.1은 이를 악문 정도'),
          '참고 그림의 기본 표정이 강하게 남아 문장의 표정을 누릅니다.', '“참고 그림의 표정과 자세는 무시”를 적고, 표정은 눈·입 모양으로 구체적으로 씁니다.'),
        L(6, '편집하면 잡티가 생긴다', '이미 만든 그림을 바탕으로 표정만 바꿀 때, 종이 질감과 거친 선이 생겼습니다.', '<div class="big2" style="max-width:320px"><div><img loading="lazy" src="assets/img/qwen21_test/cmp_haru_angry.webp" alt="cmp_haru_angry — 2.1 편집 결과, 바탕에 종이 질감 같은 잡티"><div class="lb">2.1 편집 · cmp_haru_angry</div></div></div>',
          '바탕 그림 크기와 출력 크기가 다르면 늘리고 줄이는 과정에서 잡티가 생깁니다.', '바탕 그림 크기를 그대로 쓰고(<code>keep_ref_size</code>), “같은 선·같은 바탕 유지” 줄을 넣습니다. 실행 파일에 반영했고, 고친 뒤의 그림은 아직 다시 만들지 않았습니다.'),
        L(7, '글자를 지우지 못한다', '“글자 없음”을 넣어도 책장·종이에 글자 같은 자국이 남았습니다.', '<div class="big2" style="max-width:320px"><div><img loading="lazy" src="assets/img/qwen21_test/t21.webp" alt="t21 — 2.1 시험 그림, 책장 쪽에 글자 같은 자국"><div class="lb">2.1 시험 · t21</div></div></div>',
          '책·종이·칠판 같은 낱말이 글자를 함께 부릅니다.', '칠판·종이는 비워 두고, 글이 필요하면 페이지에서 따로 겹쳐 씁니다. 글이 중요하면 GPT로 보냅니다.'),
        L(8, '같은 문장도 매번 다르다', '같은 조건에서 시드만 다른 후보 2장의 품질 차이가 컸습니다(참고 그림을 바꾼 보조 판의 후보 1·2).', '<div class="big2"><div><img loading="lazy" src="assets/img/qwen21_altref/m1_1b.webp" alt="m1_1b 후보 1 — 같은 인물이 위아래로 두 번 나옴"><div class="lb">후보 1</div></div><div><img loading="lazy" src="assets/img/qwen21_altref/m1_1b__v2.webp" alt="m1_1b 후보 2 — 한 명만 나옴"><div class="lb">후보 2</div></div></div>',
          '그림은 무작위 잡음에서 출발하므로 시드가 바뀌면 결과도 바뀝니다.', '로컬은 비용이 없으니 후보를 2~3장 뽑아 고릅니다. 고른 시드를 기록해 두면 다시 만들 수 있습니다.'),
        L(9, '작업대와 시간에 묶인다', f'16GB에서는 서버 두 개를 동시에 켤 수 없고, 장당 평균 {S21["mean"]}초가 걸립니다. 참고 그림이 1장 늘면 약 {round(S21["two"]-S21["one"])}초가 더 붙습니다.', tpanel,
          '파일 합이 작업대보다 커서 번갈아 올려야 하고(1부), 참고 그림도 글 이해 모델이 읽어야 합니다.', '꾸러미를 엔진별로 나눠 돌리고, 참고 그림은 필요한 만큼만 붙입니다.'),
        L(10, '라이선스가 용도를 정한다', '2.1은 Qwen Research License로 연구·평가 목적에 한합니다. 2511은 Apache 2.0입니다.', '',
          '모델을 만든 곳이 배포 조건을 다르게 정했습니다.', '상업용 그림은 2511 또는 GPT로 만들고, 2.1은 비상업 해설·평가에 씁니다. 판단이 필요하면 라이선스 원문을 직접 확인하세요.'),
    ])
    body = f'''<div class="cover">표지 그림 준비 중</div><h1>3부 · 로컬의 한계 10가지</h1><p class="lead">2부의 124쌍에서 실제로 나온 문제를 모았습니다. 한계마다 무엇이 일어났나 → 왜 생기나 → 어떻게 줄이나.</p>
{three('로컬 그림에서 반복해서 막히는 곳 10가지', '막히는 곳을 알면 다시 뽑을지, 문장을 고칠지, GPT로 보낼지 바로 정할 수 있습니다', '그림 검수와 꾸러미 문장 고치기', ABBR)}
<section id="task"><h2>오늘의 과제</h2>{talk([('시아','이상한 그림들, 그냥 다시 뽑으면 되지 않을까요?'),('주판봇','열 번 뽑으면 하나는 맞겠죠!'),('초파리','왜 생기는지 알면 한 번에 줄일 수 있어요.'),('박사','한계마다 원인과 줄이는 법을 짝지어 봅시다.')])}</section>
<section id="limits"><h2>한계 10가지</h2>{cards}
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>AI가 “로컬 모델은 참고 그림을 붙이면 더 정확해진다”고 했습니다. 이 편의 결과와 맞나요?</p><details><summary>답 보기</summary><p>반만 맞습니다. 생김새(머리색·안경)는 정확해졌지만, 설정 시트를 붙이면 2511은 화풍을, 2.1은 배치를 베꼈습니다(한계 1). 어떤 참고 그림인지가 중요합니다.</p></details></div>
<div class="box"><h4>주의할 점</h4><p>원인 설명은 이 서버에서 본 결과를 바탕으로 한 추정입니다. 모델 안에서 실제로 무엇이 일어나는지 확인한 것은 아닙니다.</p></div>
{quiz('같은 인물이 여러 번 나오는 문제를 줄이는 가장 직접적인 방법은?', ['단계 수 늘리기', '설정 시트 대신 한 명만 있는 전신 그림을 참고로 쓰기', '그림 크기 키우기'], 1, '시트의 여러 모습 배치를 따라 그리는 것이 원인이므로 참고 그림을 바꿉니다.')}
{quiz('편집할 때 잡티를 줄이는 방법은?', ['바탕 그림 크기를 그대로 쓰기', '후보를 줄이기', '참고 그림을 늘리기'], 0, '크기를 늘리고 줄이는 과정에서 잡티가 생기므로 크기를 맞춥니다.')}</section>
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>묶음</th><th>한계</th><th>먼저 할 일</th></tr>
<tr><td>참고 그림</td><td>1 시트 따라 그림 · 2 구도 · 3 몸 잘림 · 5 표정</td><td>한 명짜리 전신 참고 그림으로 바꾸기</td></tr>
<tr><td>문장</td><td>4 소품 · 7 글자</td><td>중요한 지시는 앞쪽에, 글자는 페이지에서</td></tr>
<tr><td>도구</td><td>6 잡티 · 8 매번 다름 · 9 시간</td><td>크기 맞추기, 후보 여러 장, 꾸러미 나누기</td></tr>
<tr><td>용도</td><td>10 라이선스</td><td>상업용은 2511·GPT</td></tr></table></div>
{talk([('박사','한계를 알았으니, 이제 그림마다 어디로 보낼지 정해 봅시다.'),('하루','<a href="04_choose.html">4부로</a>')])}</section>'''
    page('03_limits.html', '3부 · 로컬의 한계 10가지', '1:1 비교 124쌍에서 나온 로컬 그림의 한계 10가지와 원인, 줄이는 법', body,
         [('Concept', '참고 그림 베끼기', '2511은 화풍, 2.1은 배치를 따라 그림'), ('Method', '로컬 전용 참고 그림', '한 명만 있는 전신·바스트 그림'),
          ('Method', '구도만 바꾸기', '전신 한 장을 붙여 바스트를 만듦'), ('Concept', '라이선스', '2.1은 연구·평가 목적'), ('OpenQuestion', '원인 추정', '모델 내부에서 확인한 것은 아님')])

    # ============================================================ 4부
    QN[0] = 0
    ch_panel = '''<div class="panel" id="p-choose"><div class="ttl">실험 · 이 그림은 어디로?</div>
<div class="ctrl env"><label><input type="checkbox" name="com"> 상업용으로 쓴다</label></div>
<div class="ctrl me"><label>인물 수 <select name="p"><option>1</option><option>2</option><option>3</option><option>4</option></select></label><label>참고 그림 <select name="r"><option>1</option><option>2</option><option>3</option><option>4</option></select></label>
<label><input type="checkbox" name="txt"> 그림 속 글자가 꼭 필요</label><label><input type="checkbox" name="cnt"> 도형·소품 개수가 정확해야 함</label><label><input type="checkbox" name="pix"> 16비트 픽셀 표지</label></div>
<div class="readout" id="choose-out"></div></div>'''
    s1 = step(1, '먼저 용도를 묻는다', ['기준: 상업용인가', '일상: 빌린 책'],
        '<p>그림이 아무리 좋아도 쓸 수 없는 곳에 쓰면 문제가 됩니다.</p><p>그래서 가장 먼저 “상업용인가”를 묻습니다. 상업용이면 2.1은 빼고 2511이나 GPT 중에서 고릅니다. <b>쉽게 말하면</b> 도서관 책은 읽을 수는 있어도 팔 수는 없습니다.</p>',
        '<p>빌린 물건은 쓰는 범위가 정해져 있습니다.</p>', '<p>이 연구실의 해설 사이트는 비상업이라 2.1로 본문 그림을 만들 수 있습니다. 판매용 굿즈 그림은 다릅니다.</p>',
        [('박사','판매용 포스터를 2.1로 만들어도 될까요?'),('주판봇','그림이 더 예쁘니 2.1이요!'),('초파리','라이선스부터 봐요.'),('하루','2.1은 연구·평가 목적이에요. 판매용이면 2511이나 GPT예요.')],
        '', '<p>① 용도가 첫 번째 거름망입니다. ② 그다음에 인물 수·글자·개수를 봅니다. ③ 작업 요령: 꾸러미 줄마다 용도를 적어 두세요.</p>',
        'AI가 “오픈소스니까 어디든 써도 된다”고 했습니다. 맞을까요?', '<p>아닙니다. 공개되어 있어도 라이선스마다 허용 범위가 다릅니다. 2.1은 연구·평가 목적에 한합니다.</p>',
        '<p>이 페이지는 법률 판단을 하지 않습니다. 사실만 적었으니 판단은 원문을 보고 하세요.</p>',
        quiz('판매용 그림에 쓸 수 있는 조합은?', ['2.1', '2511 또는 GPT', '아무거나'], 1, '2.1은 연구·평가 목적에 한합니다.'))
    s2 = step(2, '인물 수·글자·개수로 거른다', ['기준: 3명 이상, 글자, 개수', '일상: 짐 크기로 택배 고르기'],
        '<p>3부의 한계는 특정 장면에서 반복됩니다. 인물이 많거나, 그림 속 글자가 필요하거나, 개수가 정확해야 할 때입니다.</p><p>그래서 이런 장면은 처음부터 GPT로 보냅니다. <b>쉽게 말하면</b> 큰 짐은 처음부터 화물 택배로 보냅니다.</p>',
        '<p>짐 크기를 보고 택배 종류를 고르면 다시 포장할 일이 없습니다.</p>', '<p>16비트 픽셀 표지는 로컬에서 픽셀 크기가 고르지 않게 나와 GPT로 보냅니다.</p>',
        [('박사','인물 셋이 나오는 장면은 어디로 보낼까요?'),('주판봇','로컬이 공짜니까 로컬이요!'),('초파리','아래 실험판에 넣어 봐요.'),('하루','인물 3명, 참고 그림 3장 → GPT로 나와요. 얼굴이 섞이기 쉬워서요.')],
        ch_panel, '<p>① 상업용·인물 3명 이상·참고 그림 4장 이상·글자·정확한 개수·픽셀 표지는 GPT 쪽입니다. ② 나머지 1~2명 장면은 로컬 2.1이 비용 없이 충분합니다. ③ 작업 요령: 로컬로 보낼 때는 한 명짜리 참고 그림을 씁니다.</p>',
        'AI가 “인물 4명 장면도 로컬로 여러 번 뽑으면 된다”고 했다면?', '<p>뽑을 수는 있지만 얼굴이 섞이기 쉽고, 검수 시간이 더 듭니다. 처음부터 GPT로 보내는 편이 빠릅니다.</p>',
        '<p>기준은 이 서버·이 두 엔진에서 본 결과로 정한 예시입니다. 모델이 바뀌면 다시 확인하세요.</p>',
        quiz('로컬 2.1로 보내기 좋은 장면은?', ['인물 1명, 글자 없음, 비상업', '인물 4명 단체 사진', '글자가 많은 칠판'], 0, '1~2명, 글자 없음, 비상업 장면이 로컬에 맞습니다.'))
    body = f'''<div class="cover">표지 그림 준비 중</div><h1>4부 · 언제 로컬, 언제 GPT</h1><p class="lead">3부의 한계를 거꾸로 쓰면 도구를 고르는 기준이 됩니다.</p>
{three('그림마다 로컬과 GPT 중 어디로 보낼지 정하는 기준', '잘못 보내면 다시 뽑고 검수하는 시간이 더 듭니다', '그림 꾸러미의 줄마다 엔진을 적을 때', ABBR)}
<section id="task"><h2>오늘의 과제</h2>{talk([('박사','다음 편 그림 40장을 어디로 보낼지 정해 봅시다.'),('주판봇','전부 로컬! 공짜니까요.'),('초파리','한계가 나오는 장면은 빼야죠.'),('X2','용도부터 거르고, 그다음 장면을 봐요.')])}</section>
{s1}{s2}
<section id="sum"><h2>정리 — 고르는 순서</h2><ol><li>상업용이면 2.1 제외 → 2511 또는 GPT</li><li>인물 3명 이상·참고 그림 4장 이상 → GPT</li><li>그림 속 글자·정확한 개수·16비트 픽셀 표지 → GPT</li><li>나머지 → 로컬 2.1 (한 명짜리 참고 그림, 후보 2~3장)</li></ol>
{talk([('박사','직접 골라 봐야 손에 익습니다.'),('하루','<a href="practice/index.html">실전 연습장으로</a>')])}</section>'''
    page('04_choose.html', '4부 · 언제 로컬, 언제 GPT', '용도·인물 수·글자·개수로 로컬과 GPT를 고르는 기준', body,
         [('Method', '도구 고르기 순서', '용도 → 인물 수 → 글자·개수'), ('Application', '꾸러미 엔진 표기', '줄마다 engine 값'), ('Analogy', '택배 고르기', '짐 크기로 택배 종류를 고름')])

    # ============================================================ 연습장
    QN[0] = 0
    body = '''<h1>실전 연습장 · 내 그림은 어디로?</h1><p class="lead">그림 주문서를 받아 로컬(2.1·2511)과 GPT 중 하나로 보냅니다. 초록은 주어진 조건, 파랑은 내 결정입니다.</p>
<section id="desk"><h2>주문서 데스크</h2><div class="panel" id="p-practice"><div class="ttl">주문서 <span id="pr-no"></span></div><div class="box" id="pr-order"></div>
<div class="ctrl me"><span>보낼 곳:</span><button class="btn" data-v="21">로컬 2.1</button><button class="btn" data-v="25">로컬 2511</button><button class="btn" data-v="gpt">GPT</button></div>
<div class="readout" id="pr-out">주문서를 읽고 보낼 곳을 누르세요.</div><div class="talk" id="pr-talk"></div>
<p><button class="btn" id="pr-next">다음 주문서</button></p></div>
<h3>미션</h3><div class="mission" id="m1">① 상업용 주문서를 2.1로 보내지 않고 처리하기</div><div class="mission" id="m2">② 인물 3명 이상 주문서를 GPT로 보내기</div><div class="mission" id="m3">③ 로컬 2.1이 맞는 주문서를 2.1로 보내기</div>
<div class="box"><h4>마무리</h4><p>여러 주문서를 처리해 보면 “공짜인가”보다 “다시 뽑고 검수하는 시간”이 더 큰 비용이라는 것이 보입니다. 판정 기준은 이 서버에서 본 결과로 정한 교육용 예시이며, 법률·사업 판단이 아닙니다.</p>
<p>배운 곳 다시 보기: <a href="../03_limits.html">3부 한계</a> · <a href="../04_choose.html">4부 고르는 순서</a></p></div></section>'''
    page('practice/index.html', '실전 연습장 · 내 그림은 어디로?', '그림 주문서를 로컬과 GPT 중 어디로 보낼지 직접 판정해 보는 연습장', body,
         [('Application', '주문서 판정', '용도·인물 수·글자·개수로 보낼 곳 정하기')])

def panels_js():
    open('assets/panels.js', 'w', encoding='utf-8').write(open('build/js_panels.js', encoding='utf-8').read())

if __name__ == '__main__':
    build(); panels_js()
    import part1; part1.build()
    import part234; part234.build()
    json.dump(NUMS, open('build/numbers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', NUMS)
