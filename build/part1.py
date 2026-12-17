# -*- coding: utf-8 -*-
"""1부 · 로컬로 그리기 — 도식 애니메이션 + 작화선생·박사 해설 판."""
import json, html
import build as B

N = {'작화선생': 'teacher', '박사': 'doctor', '초파리': 'fruitfly', '주판봇': 'jupanbot', '하루': 'haru'}
E = {'기쁨': 'e01', '놀람': 'e04', '설명': 'e07', '생각': 'e09', '보통': 'e13', '머쓱': 'e14', '뿌듯': 'e16', '반짝': 'e19', '땀': 'e20', '눈물': 'e21', '멍': 'e23', '충격': 'e24'}

def T(lines):
    """lines: (이름, 표정, 말). 화면에 들어오면 한 줄씩 나타난다."""
    h = ''.join(f'<div class="line pop"><img src="assets/chars/{N[n]}_{E[e]}.webp" alt="{n}({e})"><div class="bub"><span class="nm">{n}</span><span class="tx">{t}</span></div></div>' for n, e, t in lines)
    return f'<div class="talk anim">{h}</div>'

def J(lines):
    return [dict(n=n, f=f'assets/chars/{N[n]}_{E[e]}.webp', e=e, t=t) for n, e, t in lines]

SRC = [
    ('Qwen 공식 사이트', 'https://qwen.ai', '웹사이트로 쓰는 길의 입구'),
    ('Qwen-Image-2.1 공식 저장소(GitHub, QwenLM)', 'https://github.com/QwenLM/Qwen-Image-2.1', '모델 소개, 지원 크기, 공개일(2026-09-20), 라이선스'),
    ('Qwen-Image-2.1 모델 파일(Hugging Face, Qwen)', 'https://huggingface.co/Qwen/Qwen-Image-2.1', '원본 가중치(그림 모델 파일)'),
    ('Qwen 공식 블로그 — Qwen-Image-2.1', 'https://qwen.ai/blog?id=qwen-image-2.1', '발표 글'),
    ('ComfyUI 공식 문서 — Qwen-Image-2.1 기본 워크플로', 'https://docs.comfy.org/tutorials/image/qwen/qwen-image-2-1', '이 서버가 쓴 노드 구성과 기본 25단계의 출처'),
    ('ComfyUI용 모델 파일(Hugging Face, Comfy-Org)', 'https://huggingface.co/Comfy-Org/Qwen-Image-2.1', 'ComfyUI에서 바로 읽는 한 파일 묶음'),
    ('Alibaba Cloud Model Studio — Qwen-Image API 문서', 'https://www.alibabacloud.com/help/en/model-studio/qwen-image-api', 'API로 부를 때의 주소·인증·모델 이름'),
]

def flow_panel():
    steps = [
        dict(t='① 부탁 창', d='qwen_local.py가 문장·참고 그림·시드를 정리해 서버로 보냅니다.', who=J([
            ('박사', '설명', '부탁 창은 주문서만 씁니다. “하루, 웃는 얼굴, 시드 1234” 이런 식으로요.'),
            ('작화선생', '설명', '그림 쪽에서 보면 이게 <b>콘티</b>예요. 아직 선 하나 안 그었어요.'),
            ('주판봇', '반짝', '주문서라면 자신 있습니다. 제 주판으로 1초 만에 써 드리죠!'),
            ('초파리', '생각', '쓰는 건 빠른데, 시드를 빼먹으면 다시 못 만들어요.')])),
        dict(t='② ComfyUI 서버', d='주문서를 받아 노드 순서대로 일을 나눕니다. 모델은 이미 올라와 있습니다.', who=J([
            ('박사', '설명', '서버는 주방장입니다. 주문서를 보고 누구에게 무엇을 시킬지 정해요.'),
            ('작화선생', '기쁨', '화실로 치면 반장이네요. 붓은 안 들고 지시만!'),
            ('주판봇', '뿌듯', '저도 반장 할 수 있습니다. 지시만 하면 되니까요.'),
            ('초파리', '멍', '…지난번에 주문서를 거꾸로 붙인 게 누구였더라.')])),
        dict(t='③ 글 이해 모델', d='문장과 참고 그림을 읽어 그림 모델이 알아듣는 숫자 묶음으로 바꿉니다.', who=J([
            ('박사', '설명', 'Qwen3-VL이라는 모델이 문장과 참고 그림을 함께 읽고 숫자로 바꿉니다.'),
            ('작화선생', '설명', '여기서 <b>머리색·안경·옷</b> 같은 설정이 정해져요. 참고 그림을 붙이는 까닭이 이거예요.'),
            ('초파리', '생각', '그래서 참고 그림이 한 장 늘면 한 장에 13~14초가 더 걸렸어요. 읽을 게 늘어서요.'),
            ('주판봇', '땀', '읽는 데도 시간이 드는군요. 저는 안 읽고 그냥 그리는데…')])),
        dict(t='④ 그림 모델 25단계', d='잡음에서 시작해 25번 고쳐 그리며 또렷하게 만듭니다.', who=J([
            ('박사', '설명', '그림 모델은 처음에 모래알 같은 잡음을 깔고, 25번에 걸쳐 조금씩 고칩니다.'),
            ('작화선생', '반짝', '작화로 치면 <b>러프 → 밑그림 → 펜선 → 채색</b>을 25번에 나눠 하는 거예요. 앞쪽 몇 번에서 구도가 정해져요.'),
            ('주판봇', '반짝', '그럼 한 번에 끝내면 25배 빠르겠네요!'),
            ('초파리', '보통', '한 번에 하면 덩어리만 나와. 아래 단계 2 실험판에서 직접 봐.')])),
        dict(t='⑤ 색 되살리기', d='작게 압축된 결과를 사람 눈에 보이는 색과 크기로 펼칩니다.', who=J([
            ('박사', '설명', '그림 모델은 작게 접힌 상태로 그립니다. VAE가 그걸 펼쳐 진짜 색으로 바꿔요.'),
            ('작화선생', '설명', '필름 사진을 인화하는 단계예요. 여기서 잘못되면 색이 탁해져요.'),
            ('초파리', '생각', '이 파일이 빠졌을 때는 서버가 시작도 못 했어요.')])),
        dict(t='⑥ 저장', d='PNG 파일과 log 한 줄(시간·시드·참고 그림)을 남깁니다.', who=J([
            ('박사', '뿌듯', '마지막으로 그림 파일과 기록 한 줄을 남깁니다. 이 기록 덕분에 2부의 시간 비교가 가능했어요.'),
            ('작화선생', '기쁨', '완성! 그런데 그림만 보고 끝내면 안 돼요. 손가락 개수부터 세 보세요.'),
            ('주판봇', '반짝', '손가락이라면 제 주판으로…'),
            ('초파리', '멍', '그건 셀 수 있지.')])),
    ]
    nodes = ''.join(f'<g class="fn" data-i="{i}"><rect x="{12+i*158}" y="70" width="140" height="74" rx="14"/><text x="{82+i*158}" y="104" text-anchor="middle" class="fnt">{s["t"]}</text><text x="{82+i*158}" y="126" text-anchor="middle" class="fns">{["주문서","주방장","통역","화가","인화","보관"][i]}</text></g>' for i, s in enumerate(steps))
    arrows = ''.join(f'<path d="M{152+i*158} 107 L{170+i*158} 107" class="fa" marker-end="url(#ah)"/>' for i in range(5))
    svg = f'''<svg viewBox="0 0 960 200" class="flowsvg" role="img" aria-label="부탁 창에서 저장까지 여섯 단계 흐름도">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#0f8f84"/></marker></defs>
<text x="12" y="40" class="fnz">내 컴퓨터 안 (인터넷으로 나가지 않음)</text><rect x="4" y="52" width="952" height="110" rx="18" class="zone"/>
{arrows}{nodes}<circle r="9" class="pk" cx="82" cy="170"/></svg>'''
    data = json.dumps(steps, ensure_ascii=False)
    return f'''<div class="panel" id="p-flow"><div class="ttl">애니메이션 · 그림 한 장이 만들어지는 여섯 단계</div>
<div class="tblwrap">{svg}</div>
<div class="ctrl me"><button class="btn" id="fl-prev">◀ 이전</button><button class="btn on" id="fl-play">▶ 자동 재생</button><button class="btn" id="fl-next">다음 ▶</button><span id="fl-no"></span></div>
<div class="readout"><b id="fl-t"></b> — <span id="fl-d"></span></div><div class="talk" id="fl-talk"></div></div>
<script>window.FLOW={data};</script>'''

def noise_panel():
    return '''<div class="panel" id="p-noise"><div class="ttl">실험 · 잡음에서 그림으로 (25단계)</div>
<div class="pair2"><div><canvas id="nz" width="240" height="351" style="width:100%;max-width:300px;border-radius:12px;border:1px solid #d5dbe2;background:#fff"></canvas></div>
<div><div class="ctrl env"><label>시드 <input type="number" name="seed" value="1234" min="0" max="99999" style="width:90px"></label></div>
<div class="ctrl me"><label>단계 <input type="range" name="st" min="0" max="25" value="0"></label><button class="btn" id="nz-play">▶ 25단계 재생</button></div>
<div class="readout" id="nz-out"></div></div></div></div>'''

def mem_panel():
    G = B.GBs
    return f'''<div class="panel" id="p-mem2"><div class="ttl">애니메이션 · 16GB 작업대에 번갈아 올리기</div>
<div class="ctrl me"><button class="btn on" data-m="swap">번갈아 올리기 (실제 방식)</button><button class="btn" data-m="all">한꺼번에 올리기</button><button class="btn" id="mem-play">▶ 재생</button></div>
<svg viewBox="0 0 960 150" class="memsvg" role="img" aria-label="그래픽 메모리 16GB 막대에 파일이 올라가고 내려가는 모습">
<rect x="20" y="40" width="800" height="56" rx="10" class="mbg"/><line x1="820" y1="30" x2="820" y2="110" class="mlim"/><text x="826" y="28" class="mtx">16GB 한도</text>
<rect id="mb-clip" x="20" y="40" width="0" height="56" class="mclip"/><rect id="mb-unet" x="20" y="40" width="0" height="56" class="munet"/><rect id="mb-vae" x="20" y="40" width="0" height="56" class="mvae"/>
<text x="20" y="128" class="mtx" id="mb-lab"></text></svg>
<div class="readout" id="mem2-out"></div>
<p class="lead">파일 크기 · 글 이해 {G['clip']}GB, 그림 모델 {G['unet']}GB, 색 되살리기 {G['vae']}GB (이 서버에 받은 파일의 실제 바이트)</p></div>'''

def ways_panel():
    return '''<div class="panel" id="p-ways"><div class="ttl">애니메이션 · Qwen을 쓰는 세 가지 길</div>
<svg viewBox="0 0 960 260" class="waysvg" role="img" aria-label="웹사이트, API, 로컬 세 가지 사용 방법의 데이터 흐름">
<g class="wl"><text x="20" y="30" class="wt">① 웹사이트</text><rect x="20" y="42" width="130" height="44" rx="10" class="wb"/><text x="85" y="69" text-anchor="middle" class="ws">내 브라우저</text>
<path id="w1" d="M150 64 L520 64" class="wp"/><rect x="520" y="42" width="190" height="44" rx="10" class="wc"/><text x="615" y="69" text-anchor="middle" class="ws">qwen.ai (클라우드)</text><text x="330" y="56" text-anchor="middle" class="wn">인터넷</text></g>
<g class="wl"><text x="20" y="116" class="wt">② API</text><rect x="20" y="128" width="130" height="44" rx="10" class="wb"/><text x="85" y="155" text-anchor="middle" class="ws">내 프로그램</text>
<path id="w2" d="M150 150 L520 150" class="wp"/><rect x="520" y="128" width="190" height="44" rx="10" class="wc"/><text x="615" y="155" text-anchor="middle" class="ws">Model Studio(클라우드)</text><text x="330" y="142" text-anchor="middle" class="wn">인터넷 + API 키</text></g>
<g class="wl"><text x="20" y="202" class="wt">③ 로컬 (이 편)</text><rect x="20" y="214" width="130" height="44" rx="10" class="wb"/><text x="85" y="241" text-anchor="middle" class="ws">부탁 창</text>
<path id="w3" d="M150 236 L300 236" class="wp loc"/><rect x="300" y="214" width="190" height="44" rx="10" class="wg"/><text x="395" y="241" text-anchor="middle" class="ws">내 그래픽카드</text><text x="225" y="228" text-anchor="middle" class="wn">밖으로 안 나감</text></g>
<circle r="7" class="wdot" id="wd1"/><circle r="7" class="wdot" id="wd2"/><circle r="7" class="wdot g" id="wd3"/></svg>
<div class="ctrl me"><label>비교할 것 <select name="k"><option value="0">시작하기 쉬운가</option><option value="1">비용</option><option value="2">내 그림이 어디로 가나</option><option value="3">고칠 수 있는 범위</option><option value="4">쓸 수 있는 모델</option></select></label></div>
<div class="readout" id="ways-out"></div></div>'''

def build():
    B.QN[0] = 0
    S = B.S21
    ways_tbl = '''<div class="tblwrap"><table class="tbl"><tr><th></th><th>① 웹사이트</th><th>② API</th><th>③ 로컬 (이 편)</th></tr>
<tr><td>어떻게</td><td>Qwen 공식 사이트(<a href="https://qwen.ai">qwen.ai</a>)에 접속해 대화창에 문장을 넣음</td><td>Alibaba Cloud Model Studio에 가입해 API 키를 받고, 내 프로그램이 주소로 요청</td><td>모델 파일을 받아 내 컴퓨터의 ComfyUI로 돌림</td></tr>
<tr><td>준비</td><td>계정만</td><td>계정 + API 키 + 짧은 코드</td><td>그래픽카드(이 서버는 16GB) + 설치 + 모델 파일 약 17GB</td></tr>
<tr><td>비용</td><td>서비스 정책에 따름</td><td>장수만큼 요금</td><td>전기 요금 말고는 없음</td></tr>
<tr><td>내 그림·참고 그림</td><td>서버로 올라감</td><td>서버로 올라감</td><td>내 컴퓨터 밖으로 나가지 않음</td></tr>
<tr><td>고칠 수 있는 범위</td><td>문장만</td><td>문장 + 정해진 설정값</td><td>단계 수·시드·크기·노드까지 전부</td></tr>
<tr><td>모델</td><td>서비스가 정한 최신 모델</td><td>문서에 적힌 이름으로 고름 (예: qwen-image-2.0-pro, qwen-image-3.0-pro)</td><td>공개된 모델 파일만 (2.1, 2511 등)</td></tr></table></div>'''
    src = ''.join(f'<li><a href="{u}">{t}</a> — {d}</li>' for t, u, d in SRC)
    steps = f'''
<section id="s1"><h2>단계 1 · 그림 한 장은 여섯 단계를 지나간다</h2><div class="tags"><span class="tag">방법: 서버 창 + 부탁 창</span><span class="tag">일상: 식당 주방</span></div>
<div class="box teal"><h4>왜 이렇게 나눠 일하나</h4><p>그림 모델은 한 번 불러오는 데 1~2분이 걸립니다. 그림마다 새로 불러오면 124장에 몇 시간이 더 붙습니다.</p><p>그래서 모델을 켜 둔 <b>서버</b>(ComfyUI)와 주문서만 보내는 <b>부탁 창</b>(qwen_local.py)을 나눕니다. <b>쉽게 말하면</b> 주방은 불을 켜 두고, 주문서만 계속 넣는 식당입니다.</p></div>
{T([('하루','기쁨','세 가지 길 중에 우리는 ③ 로컬이에요. 그럼 내 컴퓨터 안에서는 무슨 일이 일어나요?'),('박사','설명','좋은 질문입니다. 오늘은 그림 한 장이 어디를 거쳐 나오는지 따라가 봅니다. 저는 기계 쪽을 맡고요.'),('작화선생','기쁨','저는 그림 쪽! 단계마다 “그림에서는 무슨 일이 생기나”를 말씀드릴게요.'),('주판봇','반짝','그림은 버튼 누르면 나오는 거 아닌가요? 이 페이지 여기서 끝!'),('초파리','멍','버튼 뒤에 여섯 단계가 있어. 아래 재생 버튼부터 눌러.')])}
{flow_panel()}
<div class="box blue"><h4>풀이</h4><p>① 부탁 창은 주문서만 씁니다. ② 서버가 글 이해 → 그림 → 색 되살리기 순서로 일을 시킵니다. ③ 모든 단계가 내 컴퓨터 안에서 일어나므로 그림과 참고 그림이 밖으로 나가지 않습니다. 작업 요령: 서버 창은 끄지 말고 부탁 창만 여러 번 쓰세요. 124장 기록에서 장당 평균은 {S["mean"]}초였습니다.</p></div>
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>“서버를 켜 두면 그림이 더 좋아진다”는 설명을 AI가 했다면 맞을까요?</p><details><summary>답 보기</summary><p>아닙니다. 켜 두면 <b>기다리는 시간</b>만 줄어듭니다. 그림 품질은 엔진·문장·참고 그림·단계 수로 정해집니다.</p></details></div>
<div class="box"><h4>주의할 점</h4><p>여섯 단계는 단순하게 나눈 그림입니다. 실제 ComfyUI 안에서는 노드가 더 잘게 나뉩니다(공식 문서의 워크플로 참고).</p></div>
{B.quiz('그림의 머리색·안경 같은 설정은 주로 어느 단계에서 정해질까요?', ['① 부탁 창', '③ 글 이해 모델', '⑥ 저장'], 1, '글 이해 모델이 문장과 참고 그림을 읽어 설정을 숫자로 바꿉니다.', '참고 그림을 “읽는” 단계를 찾아보세요.')}</section>

<section id="s2"><h2>단계 2 · 잡음을 25번 고쳐 그림을 만든다</h2><div class="tags"><span class="tag">설정: 단계 수 25 · 시드</span><span class="tag">일상: 러프에서 완성까지</span></div>
<div class="pair2"><div class="box teal"><h4>왜 한 번에 안 그리나</h4><p>모델은 빈 도화지 대신 <b>잡음</b>(모래알 같은 무늬)에서 시작합니다. 한 번에 완성하려 하면 덩어리만 나옵니다.</p><p>그래서 조금씩 25번 고칩니다. 앞쪽은 구도, 가운데는 윤곽, 뒤쪽은 세부를 다듬습니다. <b>쉽게 말하면</b> 러프를 25번 덧그리는 것입니다.</p></div>
<div class="box"><h4>시드는 무엇인가</h4><p>처음 깔 잡음의 모양을 정하는 번호입니다. 시드가 같으면 같은 잡음에서 출발하므로 같은 그림이 다시 나옵니다. 2부의 1:1 비교는 이 성질을 썼습니다.</p><p class="lead">실험판의 완성 그림은 2부 1:1 비교에서 2.1이 실제로 그린 하루(m1_3a)입니다. 잡음이 걷히는 모습은 원리를 보여 주는 흉내입니다.</p><p class="lead">ComfyUI 공식 문서는 2.1 기본 워크플로를 25단계로 두고, 원래 공개된 설정은 40~50단계라고 적고 있습니다. 이 연구실의 고화질 설정(max)은 40단계입니다.</p></div></div>
{T([('하루','놀람','아까 ④번에서 초파리가 “직접 봐”라고 했죠? 25번 고친다는 게 어떤 건지 궁금해요.'),('작화선생','설명','그림쟁이 눈으로 보면 이건 익숙한 순서예요. 큰 덩어리부터, 세부는 맨 나중에.'),('박사','설명','모델도 같습니다. 단계마다 “잡음을 얼마나 걷어 낼지”가 정해져 있어요.'),('주판봇','반짝','25번이면 오래 걸리니 1번만 하죠. 효율 최고!'),('초파리','생각','실험판 단계를 1에 두고 봐. 그게 네가 원하는 그림인지.'),('주판봇','눈물','…감자인지 하루인지 모르겠어요.')])}
{noise_panel()}
<div class="box blue"><h4>풀이</h4><p>① 처음 몇 단계에서 구도(머리와 몸의 자리)가 정해집니다. ② 중간에 윤곽, 마지막에 눈·입 같은 세부가 나옵니다. ③ 작업 요령: 구도가 마음에 안 들면 단계를 늘리기보다 시드를 바꾸세요. 구도는 앞쪽에서 이미 정해지기 때문입니다.</p></div>
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>“단계를 100으로 올리면 무조건 더 좋아진다”는 답을 AI가 했다면?</p><details><summary>답 보기</summary><p>그렇지 않습니다. 어느 정도부터는 시간만 늘고 그림은 거의 같습니다. 공식 문서가 단계와 설정값을 바꿔 가며 비교한 표를 따로 둔 까닭입니다.</p></details></div>
<div class="box"><h4>주의할 점</h4><p>실험판의 그림은 원리를 보여 주려고 만든 흉내입니다. 실제 모델은 작게 접힌 공간에서 고쳐 그리므로 모습이 다릅니다.</p></div>
{B.quiz('구도가 마음에 들지 않을 때 먼저 해 볼 것은?', ['단계 수를 크게 늘린다', '시드를 바꾼다', '색 되살리기 파일을 바꾼다'], 1, '구도는 앞쪽 단계에서 정해지고, 그 출발점은 시드가 정합니다.')}</section>

<section id="s3"><h2>단계 3 · 16GB 작업대에는 번갈아 올린다</h2><div class="tags"><span class="tag">설정: 그래픽 메모리 16GB</span><span class="tag">일상: 좁은 책상</span></div>
<div class="pair2"><div class="box teal"><h4>왜 번갈아 올리나</h4><p>그래픽 메모리는 그림을 그리는 작업대입니다. 2.1의 파일 세 개를 더하면 {B.GBsum}GB라 16GB 작업대를 넘칩니다.</p><p>그래서 글 이해 모델을 먼저 쓰고 내린 뒤 그림 모델을 올립니다. <b>쉽게 말하면</b> 좁은 책상에서 사전을 보고 덮은 뒤 도화지를 펴는 방식입니다.</p></div>
<div class="box"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4>{T([('하루','놀람','다 더하면 16GB를 넘는데 어떻게 돌아가요?')])}
<p><b>숫자로 한 번 해 보기</b><br>① {B.GBs['unet']} + {B.GBs['clip']} + {B.GBs['vae']} = {B.GBsum}GB<br>② {B.GBsum} − 16 = {round(B.GBsum-16,2)}GB 넘침<br>③ 글 이해 모델을 내리면 {round(B.GBs['unet']+B.GBs['vae'],2)}GB → 16GB 안</p>
<p><b>학교 수학으로 보면</b> 부등식: 동시에 올린 파일 합 ≤ 16</p>{T([('하루','기쁨','한꺼번에가 아니라 차례로 올리니까 되는 거군요!')])}</div></div>
{T([('하루','생각','책상이 좁으면… 2511 서버랑 2.1 서버를 같이 켜도 돼요?'),('박사','설명','바로 그 문제입니다. 같은 까닭으로 2511 서버와 2.1 서버를 동시에 켜면 작업대가 모자랍니다.'),('주판봇','뿌듯','16GB면 넉넉하죠. 제 주판알도 16개인데 다 들어가요.'),('초파리','멍','주판알은 메모리가 아니야…'),('작화선생','기쁨','책상 좁은 화가는 다 알아요. 팔레트를 펴면 스케치북을 접어야 한다는 걸!')])}
{mem_panel()}
<div class="box blue"><h4>풀이</h4><p>① 한꺼번에 올리면 {round(B.GBsum-16,2)}GB가 넘칩니다. ② 번갈아 올리면 가장 클 때도 {B.GBs['clip']}GB 또는 {round(B.GBs['unet']+B.GBs['vae'],2)}GB입니다. ③ 작업 요령: 그래픽 메모리를 쓰는 다른 프로그램과 서버 두 개를 동시에 켜지 마세요.</p></div>
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>“16GB가 부족하니 이 모델은 못 돌린다”는 AI 답은 맞을까요?</p><details><summary>답 보기</summary><p>틀립니다. 번갈아 올리면 돌아갑니다. 이 서버에서 124장이 모두 오류 없이 나왔습니다.</p></details></div>
<div class="box"><h4>주의할 점</h4><p>막대는 파일 크기만 더한 단순 계산입니다. 실제로는 계산하는 동안 쓰는 메모리가 조금 더 붙습니다.</p></div>
{B.quiz('파일 합이 16GB를 넘는데도 그림이 나온 까닭은?', ['파일이 압축돼서', '번갈아 올려서', '그래픽카드가 메모리를 늘려서'], 1, '글 이해 모델을 쓰고 내린 뒤 그림 모델을 올립니다.')}</section>

<section id="s4"><h2>단계 4 · 옛 방은 두고 새 방을 하나 더 만든다</h2><div class="tags"><span class="tag">방법: 폴더·환경·포트 따로</span><span class="tag">일상: 이사 대신 방 하나 더</span></div>
<div class="box teal"><h4>왜 따로 설치하나</h4><p>2.1을 2511 폴더에 덮어 설치하면, 상업용으로 쓸 수 있는 2511 환경이 망가질 수 있습니다. 2.1은 글 이해 모델·색 되살리기·노드가 모두 다릅니다.</p><p>그래서 폴더(<code>ComfyUI_21</code>), 가상환경(<code>comfyui21</code>), 포트(8189)를 따로 둡니다. <b>쉽게 말하면</b> 살던 방은 그대로 두고 옆방을 하나 더 꾸미는 것입니다.</p></div>
{T([('하루','놀람','서버 두 개를 동시에 못 켠다면, 2511이랑 2.1은 어떻게 같이 살아요?'),('박사','설명','방을 나눕니다. 부탁 창에서 <code>--engine 2.1</code>을 붙이면 8189번 방으로, <code>--engine 2511</code>이면 8188번 방으로 주문서가 갑니다.'),('작화선생','설명','화가로 치면 수채화 방과 유화 방을 나눈 거예요. 물감이 섞이면 둘 다 망치거든요.'),('주판봇','머쓱','저는 방 하나에 다 넣었다가 주판알이 섞인 적이 있습니다…'),('초파리','기쁨','그래서 나눠 두는 거야.')])}
<div class="panel" id="p-room"><div class="ttl">애니메이션 · 주문서는 어느 방으로?</div>
<div class="ctrl me"><button class="btn on" data-e="21">--engine 2.1</button><button class="btn" data-e="2511">--engine 2511</button></div>
<svg viewBox="0 0 960 190" class="roomsvg" role="img" aria-label="부탁 창에서 포트 8188과 8189 두 서버로 가는 길">
<rect x="20" y="70" width="170" height="54" rx="12" class="wb"/><text x="105" y="102" text-anchor="middle" class="ws">부탁 창</text>
<path id="r21" d="M190 97 C 400 97, 430 40, 620 40" class="wp"/><path id="r25" d="M190 97 C 400 97, 430 150, 620 150" class="wp"/>
<rect x="620" y="14" width="320" height="54" rx="12" class="wg" id="room21"/><text x="780" y="46" text-anchor="middle" class="ws">2.1 방 · ComfyUI_21 · 8189 · 연구·평가</text>
<rect x="620" y="124" width="320" height="54" rx="12" class="wc" id="room25"/><text x="780" y="156" text-anchor="middle" class="ws">2511 방 · ComfyUI · 8188 · 상업용 가능</text>
<circle r="8" class="wdot" id="rdot"/></svg><div class="readout" id="room-out"></div></div>
<details><summary>2.1 서버를 켜는 명령 보기 (cmd)</summary><pre>conda activate D:\\users\\mrobo\\comfyui21
cd /d I:\\AI\\ComfyUI_21
python main.py --listen 127.0.0.1 --port 8189</pre></details>
<div class="box blue"><h4>풀이</h4><p>① 방을 나누면 하나가 고장 나도 다른 하나는 그대로입니다. ② 포트 번호로 어느 방에 주문할지 고릅니다. ③ 작업 요령: 상업용 그림은 2511 방에서만 만드세요(라이선스, 3부 한계 10).</p></div>
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>AI가 “설치가 끝났다”고 말했습니다. 무엇으로 확인할까요?</p><details><summary>답 보기</summary><p>파일 크기(바이트)와 실제 그림 한 장으로 확인합니다. 이 서버에서는 고양이 그림 1장과 편집 1장으로 확인했습니다.</p></details></div>
<div class="box"><h4>주의할 점</h4><p>경로·포트는 이 서버의 값입니다. 다른 컴퓨터에서는 바꿔 쓰세요.</p></div>
{B.quiz('2.1을 새 폴더에 따로 설치한 가장 큰 까닭은?', ['더 빨라지므로', '상업용 2511 환경을 지키려고', '파일 크기가 작아서'], 1, '2511은 상업용으로 쓸 수 있으므로 망가지지 않게 따로 둡니다.')}</section>'''
    body = f'''<div class="cover">표지</div><h1>1부 · 로컬로 그리기</h1><p class="lead">작화선생은 그림 쪽을, 박사는 기계 쪽을 맡아 그림 한 장이 나오는 길을 따라갑니다.</p>
{B.three('Qwen을 쓰는 세 가지 길과, 내 컴퓨터에서 그림 한 장이 나오는 여섯 단계', '구조를 알아야 느리거나 멈출 때 어디를 볼지, 어느 길을 고를지 압니다', '설치·실행·고장 대처, 그리고 웹·API·로컬 중 고르기', B.ABBR + [('API', '프로그램끼리 주문을 주고받는 창구. 키(비밀번호)로 본인 확인을 함'), ('VAE', '작게 접힌 그림을 사람 눈에 보이는 색으로 펼치는 부품. 이 편에서는 “색 되살리기”'), ('작화선생', '그림 그리는 법을 가르치는 선생님. 이 부에서 그림 쪽 해설을 맡음')])}
<section id="task"><h2>오늘의 과제</h2>{T([('박사','기쁨','오늘은 돈을 내지 않고 이 서버로 하루를 그려 봅니다.'),('작화선생','설명','잠깐요, 박사님. 그 전에 Qwen을 쓰는 길이 세 가지라는 것부터 짚고 가요.'),('주판봇','반짝','세 가지 다 해 보죠! 저는 세 배 빠르니까요.'),('초파리','멍','세 배 빠르게 세 배 틀리겠지…'),('하루','기쁨','순서는 세 가지 길 → 여섯 단계 → 25번 고치기 → 작업대 → 새 방이에요!')])}</section>
<section id="ways"><h2>Qwen을 쓰는 세 가지 길 — 웹사이트, API, 로컬</h2>
<div class="box teal"><h4>왜 길이 셋인가</h4><p>같은 Qwen 그림 모델이라도 <b>그림을 누가 그리느냐</b>(Qwen의 서버인가, 내 그래픽카드인가)에 따라 준비물·비용·자유도가 달라집니다. 이 편은 세 번째, 로컬을 다룹니다.</p></div>
{T([('작화선생','설명','그림 쪽에서 보면 차이는 하나예요. <b>붓을 누가 쥐느냐</b>. 웹사이트와 API는 남의 화실, 로컬은 내 화실이에요.'),('박사','설명','기계 쪽에서 보면 웹사이트는 화면으로, API는 프로그램으로 같은 클라우드 서버에 부탁합니다. 로컬만 내 그래픽카드가 직접 그립니다.'),('주판봇','반짝','남의 화실이 편하잖아요. 청소도 안 해도 되고!'),('초파리','생각','대신 참고 그림이 남의 화실로 넘어가. 그리고 주문할 때마다 돈이 들 수도 있고.')])}
{ways_panel()}{ways_tbl}
<div class="box orange"><h4>AI 결과, 그대로 써도 될까?</h4><p>AI가 “API로 부르면 Qwen-Image-2.1이 나온다”고 했습니다. 그대로 믿어도 될까요?</p><details><summary>답 보기</summary><p>확인이 필요합니다. API 문서에 적힌 모델 이름(예: qwen-image-2.0-pro, qwen-image-3.0-pro)으로만 부를 수 있고, 2.1은 공개된 모델 파일로 로컬에서 돌렸습니다. 어떤 모델이 불리는지는 그때그때 공식 문서의 모델 목록에서 확인하세요(2026-12 기준으로 확인한 내용).</p></details></div>
<div class="box"><h4>공식 출처 — Qwen과 ComfyUI가 직접 낸 문서</h4><ul>{src}</ul><p class="lead">라이선스: Qwen-Image-2.1은 Qwen Research License(연구·평가 목적에 한함), Qwen-Image-Edit-2511은 Apache 2.0. 웹사이트·API는 각 서비스의 이용약관을 따릅니다.</p></div></section>
{steps}
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>자리</th><th>한 줄</th><th>작업 요령</th></tr>
<tr><td>세 가지 길</td><td>웹·API는 남의 서버, 로컬은 내 그래픽카드</td><td>참고 그림을 밖에 내보내기 싫으면 로컬</td></tr>
<tr><td>단계 1</td><td>여섯 단계, 모두 내 컴퓨터 안</td><td>서버 창은 켜 두기</td></tr><tr><td>단계 2</td><td>잡음을 25번 고쳐 그림</td><td>구도가 이상하면 시드부터</td></tr>
<tr><td>단계 3</td><td>16GB에 번갈아 올림 (파일 합 {B.GBsum}GB)</td><td>서버 두 개 동시 실행 금지</td></tr><tr><td>단계 4</td><td>새 엔진은 옆방에</td><td>포트로 엔진 고르기</td></tr></table></div>
{T([('박사','생각','돌릴 수는 있게 됐습니다. 그런데 2.1이 2511보다 정말 나을까요?'),('작화선생','반짝','그림쟁이 눈엔 선이 깨끗해 보였어요. 그런데 눈으로만 보면 속기 쉽죠.'),('초파리','기쁨','조건을 똑같이 맞춰서 비교해 봐요. <a href="02_compare.html">2부로</a>')])}</section>'''
    B.page('01_local.html', '1부 · 로컬로 그리기', 'Qwen을 쓰는 세 가지 길(웹·API·로컬)과 로컬에서 그림 한 장이 나오는 여섯 단계를 애니메이션으로 보는 해설', body,
           [('Concept', '웹·API·로컬', '그림을 누가 그리느냐에 따른 세 가지 사용법'), ('Concept', '잡음 고쳐 그리기', '잡음에서 시작해 여러 단계에 걸쳐 그림을 만드는 방식'),
            ('Concept', '시드', '처음 잡음의 모양을 정하는 번호'), ('Method', '번갈아 올리기', '16GB에 글 이해 모델과 그림 모델을 차례로 올림'),
            ('Application', '별도 환경 설치', '폴더·가상환경·포트 분리'), ('Analogy', '식당 주방', '서버는 켜 두고 주문서만 보냄')])
