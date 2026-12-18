# -*- coding: utf-8 -*-
"""2~4부 — 애니메이션 + 작화선생(그림)·박사(구현) 해설, 주판봇·초파리 덧붙임."""
import json, html
import build as B
from part1 import T, N, E

def box(title, body, cls=''):
    return f'<div class="box {cls}"><h4>{title}</h4>{body}</div>'
def aibox(q, a):
    return box('AI 결과, 그대로 써도 될까?', f'<p>{q}</p><details><summary>답 보기</summary>{a}</details>', 'orange')
def sec(no, title, tags, inner):
    t = ''.join(f'<span class="tag">{x}</span>' for x in tags)
    return f'<section id="s{no}"><h2>단계 {no} · {title}</h2><div class="tags">{t}</div>{inner}</section>'

# ======================================================================== 2부
def part2():
    B.QN[0] = 0
    C, S25, S21 = B.CNT, B.S25, B.S21
    clean = 124 - len({k for ks in B.LIM.values() for k in ks})
    rows = [dict(k=j['key'], a=j['alt'], l=[t for t, ks in B.LIM.items() if j['key'] in ks], t25=B.T25[j['key']][0], t21=B.T21[j['key']][0]) for j in B.JOBS]
    refs = {j['key']: j['refs'][0].split('/')[-1].split('_')[0] for j in B.JOBS}
    fair = '''<div class="panel" id="p-fair"><div class="ttl">애니메이션 · 같은 재료를 두 엔진에 똑같이 넣기</div>
<svg viewBox="0 0 960 230" class="flowsvg" role="img" aria-label="문장·참고 그림·시드가 두 엔진으로 똑같이 들어가는 그림">
<g id="fr-in"><rect x="20" y="20" width="200" height="44" rx="10" class="wb"/><text x="120" y="47" text-anchor="middle" class="ws">문장 124줄</text>
<rect x="20" y="92" width="200" height="44" rx="10" class="wb"/><text x="120" y="119" text-anchor="middle" class="ws">참고 그림 7장</text>
<rect x="20" y="164" width="200" height="44" rx="10" class="wb"/><text x="120" y="191" text-anchor="middle" class="ws">시드 124개</text></g>
<path id="fa1" d="M220 114 C 360 114, 380 60, 520 60" class="wp"/><path id="fa2" d="M220 114 C 360 114, 380 170, 520 170" class="wp"/>
<rect x="520" y="34" width="170" height="54" rx="12" class="wc"/><text x="605" y="66" text-anchor="middle" class="ws">엔진 2511</text>
<rect x="520" y="144" width="170" height="54" rx="12" class="wg"/><text x="605" y="176" text-anchor="middle" class="ws">엔진 2.1</text>
<path d="M690 61 L 760 61" class="fa" marker-end="url(#ah2)"/><path d="M690 171 L 760 171" class="fa" marker-end="url(#ah2)"/>
<defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#0f8f84"/></marker></defs>
<rect x="770" y="34" width="170" height="54" rx="12" class="wb"/><text x="855" y="66" text-anchor="middle" class="ws">그림 124장</text>
<rect x="770" y="144" width="170" height="54" rx="12" class="wb"/><text x="855" y="176" text-anchor="middle" class="ws">그림 124장</text>
<circle r="7" class="wdot" id="fd1"/><circle r="7" class="wdot g" id="fd2"/><text x="480" y="120" text-anchor="middle" class="fnz" id="fr-badge">1:1 비교 성립</text></svg>
<div class="ctrl me"><span>조건 하나를 바꿔 보기:</span><button class="btn on" data-c="none">아무것도 안 바꿈</button><button class="btn" data-c="ref">2.1만 참고 그림 바꿈</button><button class="btn" data-c="txt">2.1만 문장 바꿈</button></div>
<div class="readout" id="fair-out"></div></div>'''
    wipe = '''<div class="panel" id="p-wipe"><div class="ttl">실험 · 밀어서 비교 (왼쪽 2511 ↔ 오른쪽 2.1)</div>
<div class="ctrl me"><label>그림 <select name="k"></select></label><label>밀기 <input type="range" name="x" min="0" max="100" value="50"></label></div>
<div class="wipe" id="wipe"><img id="wp-a" alt=""><div class="wtop" id="wp-top"><img id="wp-b" alt="" data-gen-side="right"></div><div class="wbar" id="wp-bar"></div></div>
<div class="readout" id="wipe-out"></div></div>'''
    gal = f'''<div class="panel" id="p-gal"><div class="ttl">실험 · 124쌍 넘겨 보기 (왼쪽 2511, 오른쪽 2.1)</div>
<div class="ctrl me"><label>보기 <select name="f"><option value="all">전체 124쌍</option><option value="sheet">2.1 같은 인물 여러 번 ({C['sheet']})</option><option value="cut_float">2.1 몸이 잘려 떠 있음 ({C['cut_float']})</option><option value="prop_drop">2.1 소품·기호 빠짐 ({C['prop_drop']})</option><option value="face_color">2.1 얼굴색 이상 ({C['face_color']})</option><option value="color_swatch">2.1 색 견본까지 베낌 ({C['color_swatch']})</option><option value="clean">2.1 위 문제 없음 ({clean})</option></select></label>
<label>인물 <select name="c"><option value="">모두</option><option value="haru">하루</option><option value="moa">모아</option><option value="sia">시아</option><option value="doctor">박사</option></select></label></div>
<div class="readout" id="gal-out"></div><div class="gallery" id="gal"></div></div>
<script>window.PAIRS={json.dumps(rows, ensure_ascii=False)};window.REFS={json.dumps(refs)};</script>'''
    sc = dict(X1=((4, 1, 4), (2, 4, 3), '선은 2.1, 지시 따르기는 2511.'), X2=((4, 2, 4), (2, 4, 2), '2.1은 시트를 붙이면 배치를 베껴요.'), X3=((4, 1, 3), (3, 4, 3), '픽셀 계단이 사라진 건 확실히 좋아요.'))
    items = ['지시 따르기', '그림 품질', '고정값']
    avg = lambda e, i: round(sum(v[e][i] for v in sc.values()) / 3, 1)
    bars = [dict(n=items[i], a=avg(0, i), b=avg(1, i)) for i in range(3)]
    tot25 = sum(sum(v[0]) for v in sc.values()); tot21 = sum(sum(v[1]) for v in sc.values())
    score = f'''<div class="panel" id="p-score"><div class="ttl">애니메이션 · 평가단 평균 점수 (5점 만점, 예시 점수)</div><div id="sc-bars"></div>
<div class="tblwrap"><table class="tbl"><tr><th>평가단</th><th>2511 (지시·품질·고정값)</th><th>2.1 (지시·품질·고정값)</th><th>한 줄 평</th></tr>{''.join(f'<tr><td>{n}</td><td>{"·".join(map(str,v[0]))}</td><td>{"·".join(map(str,v[1]))}</td><td>“{v[2]}”</td></tr>' for n, v in sc.items())}
<tr><th>합계 (45점 만점)</th><th>{tot25}점</th><th>{tot21}점</th><th></th></tr></table></div></div><script>window.SCORE={json.dumps(bars, ensure_ascii=False)};</script>'''
    race = f'''<div class="panel" id="p-race"><div class="ttl">애니메이션 · 장당 시간 달리기 (실측 평균)</div>
<div class="ctrl me"><label>참고 그림 <select name="r"><option value="two">2장 ({S21["n2"]}장 평균)</option><option value="one">1장 ({S21["n1"]}장 평균)</option></select></label><button class="btn" id="race-go">▶ 출발</button></div>
<div class="race"><div class="lane"><span class="lb2">2511 · 4단계</span><div class="trk"><div class="car c25" id="car25"></div></div><span id="t25"></span></div>
<div class="lane"><span class="lb2">2.1 · 25단계</span><div class="trk"><div class="car c21" id="car21"></div></div><span id="t21"></span></div></div>
<div class="readout" id="race-out"></div></div><script>window.RACE={json.dumps(dict(one=[S25["one"], S21["one"]], two=[S25["two"], S21["two"]]))};</script>'''
    s1 = sec(1, '엔진 하나만 바꿔야 비교가 된다', ['방법: 1:1 비교', '고정: 문장·참고 그림·시드·요청 크기'],
        box('왜 이렇게 하나', '<p>문장이나 참고 그림까지 바꾸면, 그림이 달라진 까닭이 엔진인지 다른 것인지 알 수 없습니다.</p><p>그래서 2511로 만든 124장의 기록을 <b>한 글자도 바꾸지 않고</b> 2.1에 다시 넣었습니다. <b>쉽게 말하면</b> 같은 반죽, 같은 레시피로 오븐만 바꿔 굽는 것입니다.</p>', 'teal')
        + T([('하루', '반짝', '2511은 픽셀처럼 깨졌는데 2.1은 깨끗해요! 엔진이 좋아진 거죠?'),
             ('작화선생', '생각', '그림쟁이 눈엔 그렇게 보여요. 그런데 같은 연필로 그렸는지부터 봐야죠. 연필이 다르면 선이 다른 게 당연하니까요.'),
             ('박사', '설명', '그래서 문장·참고 그림·시드를 고정했습니다. 2511 기록을 그대로 가져와 엔진 이름만 바꿨어요.'),
             ('주판봇', '머쓱', '사실 저는 처음에 참고 그림도 바꿔서 돌렸습니다. 더 좋아 보이려고…'),
             ('초파리', '멍', '그러면 반칙이야. 그 판은 보조 자료로만 써.')])
        + fair
        + box('풀이', '<p>① 조건을 고정해야 달라진 점을 엔진 탓으로 돌릴 수 있습니다. ② 단계 수(4 대 25)와 실제 출력 크기(1024×1536 대 832×1216)는 엔진마다 정해진 설정이라 맞추지 못했습니다. ③ 작업 요령: 비교 전에 “무엇을 고정했나” 표부터 쓰세요.</p>', 'blue')
        + aibox('AI가 두 엔진 비교표를 만들어 “2.1이 30% 낫다”고 했습니다. 무엇부터 물어야 할까요?', '<p>“무엇을 고정했나요?”입니다. 문장·참고 그림·시드가 달랐다면 그 30%는 엔진 차이가 아닐 수 있습니다.</p>')
        + box('주의할 점', '<p>한 서버·한 번의 실행 결과입니다. 시드를 바꾸면 결과가 달라질 수 있습니다(3부 한계 8).</p>')
        + B.quiz('1:1 비교에서 바꾸는 것은 무엇인가요?', ['문장', '참고 그림', '엔진'], 2, '엔진이 비교 대상이므로 엔진만 바꿉니다.'))
    s2 = sec(2, '124쌍을 직접 넘겨 본다', ['자료: 실제 결과 248장', '보기: 밀어서 비교·종류별'],
        box('왜 다 보나', '<p>몇 장만 보면 “2.1이 낫다”는 한 줄 결론이 나오기 쉽습니다. 그래서 124쌍을 모두 보고, 문제가 보이는 그림을 종류별로 셌습니다. <b>쉽게 말하면</b> 시험지를 다 채점한 뒤 틀린 유형을 모으는 것입니다.</p>', 'teal')
        + T([('작화선생', '설명', '그림을 볼 때는 두 가지를 따로 봐요. <b>선이 깨끗한가</b>, 그리고 <b>시킨 대로 그렸나</b>.'),
             ('박사', '설명', '기계 쪽에서는 그걸 숫자로 셉니다. 같은 인물이 여러 번 나온 그림, 몸이 잘린 그림, 소품이 빠진 그림.'),
             ('주판봇', '반짝', '세는 건 제 전문이죠! 하나, 둘, 셋… 스물넷!'),
             ('초파리', '기쁨', '오늘은 맞게 셌네. 2.1은 24쌍에서 같은 인물을 여러 번 그렸어.')])
        + wipe + gal
        + box('풀이', f'<p>① 2.1은 픽셀 계단 테두리가 사라졌지만, 같은 인물 여러 번({C["sheet"]}쌍)·몸 잘림({C["cut_float"]}쌍)·소품 빠짐({C["prop_drop"]}쌍)이 생겼습니다. ② 이런 문제가 없는 2.1 그림은 {clean}장입니다. ③ 작업 요령: 꾸러미마다 문제 유형을 세어 두세요.</p>', 'blue')
        + aibox('“2.1 그림이 다 깨끗하다”는 요약을 AI가 썼다면?', f'<p>깨끗한 것은 <b>선</b>입니다. 시킨 대로 그렸는지까지 보면 {124-clean}쌍에 문제가 있습니다.</p>')
        + box('주의할 점', '<p>문제 분류는 이 연구실이 눈으로 본 결과입니다. 색 견본 2장은 “여러 번”에도 함께 넣었습니다.</p>')
        + B.quiz('2.1에서 가장 많이 나온 문제는?', ['소품이 빠짐', '같은 인물을 여러 번 그림', '얼굴색 이상'], 1, f'{C["sheet"]}쌍으로 가장 많았습니다.'))
    s3 = sec(3, '항목별로 채점하면 강점이 반대다', ['평가: X1·X2·X3', '항목: 지시·품질·고정값'],
        box('왜 항목을 나누나', '<p>총점 하나로는 어디가 좋아지고 어디가 나빠졌는지 보이지 않습니다. 그래서 평가단이 세 항목을 따로 매겼습니다. <b>쉽게 말하면</b> 성적표를 과목별로 받는 것입니다.</p>', 'teal')
        + T([('작화선생', '설명', '<b>그림 품질</b>은 선과 테두리, <b>지시 따르기</b>는 구도·인물 수, <b>고정값</b>은 머리색·안경 같은 설정이에요.'),
             ('박사', '생각', '총점은 비슷한데 막대를 보면 엇갈립니다.'),
             ('주판봇', '반짝', '총점이 비슷하면 아무거나 쓰면 되죠!'),
             ('초파리', '생각', '국어 100 수학 0이랑, 국어 0 수학 100이 같은 학생이야?'),
             ('주판봇', '땀', '…다른 학원에 보내야겠네요.')])
        + score
        + box('풀이', f'<p>① 총점은 2511 {tot25}점, 2.1 {tot21}점으로 비슷합니다. ② 2511은 지시 따르기가, 2.1은 그림 품질이 높습니다. ③ 작업 요령: 설정 시트를 빼면 2.1의 약점(여러 번 그림)이 줄어듭니다(3부 한계 1).</p>', 'blue')
        + aibox('“총점이 비슷하니 두 엔진은 같다”는 AI 결론은?', '<p>틀립니다. 항목별 강점이 반대라서, 무엇에 쓰느냐에 따라 답이 달라집니다.</p>')
        + box('주의할 점', '<p>점수는 평가단이 124쌍을 보고 매긴 <b>예시값</b>입니다. 사람마다 다를 수 있습니다.</p>')
        + B.quiz('2.1이 2511보다 확실히 나은 항목은?', ['지시 따르기', '그림 품질(선·테두리)', '둘 다'], 1, '픽셀 계단 테두리가 사라지고 선이 깨끗해졌습니다.'))
    s4 = sec(4, '시간은 초시계로 잰다', ['자료: 실행 기록 248줄', '비교: 장당 초'],
        box('왜 기록을 보나', '<p>단계가 6배 넘게 많으니 6배 느릴 것 같지만, 엔진 구조가 다르면 그렇지 않을 수 있습니다. 그래서 두 엔진의 실행 기록에서 장당 걸린 초를 그대로 비교했습니다.</p>', 'teal')
        + T([('박사', '생각', '단계가 4에서 25로 늘었습니다. 시간은 얼마나 늘었을까요?'),
             ('주판봇', '반짝', '6배요! 제가 계산했습니다. 점심 먹고 와도 안 끝나요.'),
             ('작화선생', '기쁨', '그림쟁이도 덧그리는 횟수보다 손이 빠른지가 중요하더라고요.'),
             ('초파리', '설명', '출발 버튼 눌러 봐. 기록대로 달려.'),
             ('주판봇', '충격', '…2.1이 더 빨라요?!')])
        + race
        + box('풀이', f'<p>① 2511 평균 {S25["mean"]}초, 2.1 평균 {S21["mean"]}초로 비슷합니다. ② 시간을 크게 바꾸는 것은 참고 그림 수입니다(2.1에서 1장 → 2장이면 {round(S21["two"]-S21["one"],1)}초 더). ③ 작업 요령: 참고 그림은 꼭 필요한 만큼만 붙이세요. 124장 전체는 2511 {S25["total"]}분, 2.1 {S21["total"]}분이었습니다.</p>', 'blue')
        + aibox('“단계가 많으니 2.1은 느리다”는 설명을 AI가 했다면?', '<p>이 서버 기록과 맞지 않습니다. 단계 수 하나로 속도를 짐작하지 말고 기록을 보세요.</p>')
        + box('주의할 점', '<p>이 서버(RTX 5060 Ti 16GB) 기록입니다. 2511은 빠른 LoRA, 2.1은 압축(int8) 모델 값입니다.</p>')
        + B.quiz('이 서버에서 장당 시간을 가장 크게 바꾼 것은?', ['단계 수', '참고 그림 수', '파일 이름'], 1, f'참고 그림이 1장에서 2장으로 늘면 약 {round(S21["two"]-S21["one"])}초 더 걸렸습니다.'))
    body = f'''<div class="cover">표지</div><h1>2부 · 2511과 2.1 나란히 보기</h1><p class="lead">같은 문장, 같은 참고 그림, 같은 시드. 엔진만 바꿔 124쌍을 만들었습니다. 작화선생은 그림을, 박사는 숫자를 봅니다.</p>
{B.three('두 엔진을 같은 조건으로 비교하는 법과 그 결과', '조건이 다르면 “좋아졌다”는 결론을 믿을 수 없습니다', '새 모델이 나올 때마다 내 그림으로 직접 비교할 때', B.ABBR)}
<section id="task"><h2>오늘의 과제</h2>{T([('박사', '기쁨', '2.1이 2511보다 낫다는 소문, 우리 그림으로 확인해 봅시다.'), ('주판봇', '반짝', '새 버전이니 무조건 낫죠! 숫자가 크잖아요. 2.1은 2511보다… 어? 작네요?'), ('작화선생', '기쁨', '이름 숫자로 그림 실력을 재면 안 돼요. 그림은 그림으로!'), ('초파리', '설명', '조건부터 맞추자. 엔진만 다르게.')])}</section>
{s1}{s2}{s3}{s4}
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>단계</th><th>한 줄</th><th>작업 요령</th></tr>
<tr><td>1</td><td>엔진 하나만 바꾼다</td><td>고정 조건 표부터</td></tr><tr><td>2</td><td>124쌍을 다 보고 문제를 센다</td><td>유형별로 세기</td></tr>
<tr><td>3</td><td>항목별 강점이 반대</td><td>용도에 따라 고르기</td></tr><tr><td>4</td><td>시간은 비슷, 참고 그림 수가 좌우</td><td>참고 그림은 필요한 만큼</td></tr></table></div>
{T([('박사', '생각', '선은 좋아졌는데 이상한 그림도 꽤 나왔습니다. 왜 그럴까요?'), ('작화선생', '반짝', '원인을 알면 고칠 수 있어요. 한계를 하나씩 모아 봐요. <a href="03_limits.html">3부로</a>')])}</section>'''
    B.page('02_compare.html', '2부 · 2511과 2.1 나란히 보기', '같은 문장·참고 그림·시드로 만든 124쌍 1:1 비교를 밀어서 비교·채점·시간 달리기 애니메이션으로 보는 해설', body,
           [('Method', '1:1 비교', '엔진만 바꾸고 문장·참고 그림·시드 고정'), ('Concept', '시드', '같으면 같은 그림이 다시 나오는 번호'), ('Application', '실행 기록 비교', 'log의 장당 초로 속도 비교'), ('OpenQuestion', '단계 수와 속도', '엔진 구조가 다르면 단계 수로 속도를 짐작할 수 없음')])

# ======================================================================== 3부
def part3():
    B.QN[0] = 0
    C, S21 = B.CNT, B.S21
    LIM = B.LIM
    ex = lambda ks: ', '.join(ks[:6]) + (' 등' if len(ks) > 6 else '')
    donut = dict(items=[['같은 인물 여러 번', C['sheet'], '#e8731a'], ['몸이 잘려 떠 있음', C['cut_float'], '#2458d6'], ['소품·기호 빠짐', C['prop_drop'], '#0f8f84'], ['얼굴색 이상', C['face_color'], '#7a3fd6']])
    cmap = f'''<div class="panel" id="p-cause"><div class="ttl">애니메이션 · 2.1 문제 지도 (124쌍 중 문제가 보인 그림)</div>
<div class="pair2"><svg viewBox="0 0 260 260" class="donut" id="dn" role="img" aria-label="문제 종류별 그림 수 도넛 차트"></svg><div><div id="dn-leg"></div>
<div class="readout" id="dn-out">조각을 누르면 원인과 한계 번호가 나옵니다.</div></div></div></div><script>window.DONUT={json.dumps(donut, ensure_ascii=False)};</script>'''
    tpanel = '''<div class="panel" id="p-time"><div class="ttl">실험 · 꾸러미 시간 미리 재기</div>
<div class="ctrl env"><label>엔진 <select name="e"><option value="21">2.1</option><option value="25">2511</option></select></label></div>
<div class="ctrl me"><label>장수 <input type="number" name="n" value="40" min="1" max="500"></label><label>참고 그림 <select name="r"><option value="1">1장</option><option value="2" selected>2장</option></select></label><label>후보 <select name="v"><option>1</option><option selected>2</option><option>3</option></select></label></div>
<div class="readout" id="time-out"></div></div>'''
    def L(no, title, what, case, talk, why, fix):
        return f'<div class="limitcard" id="l{no}"><h3>한계 {no} · {title}</h3><p><b>무엇이 일어났나</b> {what}</p>{case}{T(talk)}<p><b>왜 생기나</b> {why}</p><p><b>어떻게 줄이나</b> {fix}</p></div>'
    one = lambda src, alt, lb: f'<div class="big2" style="max-width:320px"><div><img loading="lazy" src="{src}" alt="{alt}"><div class="lb">{lb}</div></div></div>'
    cards = ''.join([
        L(1, '참고 시트를 따라 그린다', f'2511은 시트의 <b>픽셀 화풍</b>을 따라 테두리가 계단처럼 깨졌고 박사 꼬마 그림까지 따라 나왔습니다. 2.1은 시트의 <b>배치</b>를 따라 같은 인물을 여러 번 그렸습니다({C["sheet"]}쌍). m1_2a·d9_3b는 색 견본까지 그렸습니다.',
          B.big2('m1_2a', '', 'm1_2a — 2511은 픽셀 테두리, 2.1은 여러 방향 모습과 색 견본이 들어간 설정 시트가 됨') + B.big2('m2_3a', '', 'm2_3a — 2511은 박사 꼬마 그림 3개가 함께 나옴, 2.1은 한 명'),
          [('작화선생', '충격', '설정 시트는 원래 “이 사람은 이렇게 생겼다”는 메모예요. 메모를 통째로 그림에 옮기면 안 되죠!'), ('박사', '설명', '로컬 모델은 참고 그림을 “생김새 힌트”로만 쓰지 못하고 그림 전체를 닮게 만드는 쪽으로 기웁니다. 2511은 화풍을, 2.1은 배치를 따라 했어요.'), ('주판봇', '머쓱', '저도 숙제 베낄 때 이름까지 베낀 적이 있습니다.'), ('초파리', '멍', '그건 다른 문제야.')],
          '참고 그림 전체를 닮게 만드는 쪽으로 기웁니다. 엔진마다 따라 하는 부분(화풍 또는 배치)이 다릅니다.', '설정 시트 대신 인물 한 명만 그려진 깨끗한 전신 그림을 참고로 씁니다(로컬 전용 참고 그림).'),
        L(2, '구도가 바뀐다', '문장에는 바스트·얼굴 구도가 많았는데, 2.1은 전신으로 그린 그림이 많았습니다.', B.big2('m1_3a', '', 'm1_3a — 2511은 가슴 위, 2.1은 전신'),
          [('작화선생', '설명', '바스트샷은 가슴 위, 전신은 발끝까지. 카메라가 한참 물러난 거예요.'), ('박사', '생각', '참고 그림이 전신이면 2.1은 구도 지시보다 참고 그림 구도를 따랐습니다.'), ('주판봇', '반짝', '그럼 전신을 잘라 쓰면 되죠!'), ('초파리', '생각', '잘라 쓰면 크기가 작아져. 아래 방법이 나아.')],
          '참고 그림의 구도가 문장보다 세게 작용했습니다.', '전신을 먼저 만들고, 그 그림 한 장만 붙여 “구도만 바꾸기”로 바스트·얼굴을 만듭니다(1024×1024).'),
        L(3, '몸이 잘려 떠 있다', f'허리 아래가 잘린 채 빈 바탕에 떠 있는 그림이 {C["cut_float"]}쌍 나왔습니다({ex(LIM["cut_float"])}).', B.big2('m3_1a', '', 'm3_1a — 2.1은 상반신이 잘린 채 떠 있음'),
          [('작화선생', '땀', '그림쟁이가 제일 싫어하는 자르기예요. 어디서 끝나는지 애매하면 보는 사람이 불안해요.'), ('박사', '설명', '구도 지시와 참고 그림의 전신 모습이 부딪쳐, 둘을 섞은 자르기가 나온 것으로 보입니다.'), ('주판봇', '눈물', '저 그림, 다리가 어디 갔어요…'), ('초파리', '기쁨', '구도를 숫자로 적으면 줄어.')],
          '두 지시가 부딪쳐 어중간한 자르기가 나옵니다.', '구도를 숫자로 적습니다(“정수리부터 가슴 가운데까지”). 후보를 2~3장 뽑아 고릅니다.'),
        L(4, '소품과 기호를 빠뜨린다', f'과자·책상·목도리·눈물 같은 소품과 기호가 빠진 그림이 {C["prop_drop"]}쌍 나왔습니다({ex(LIM["prop_drop"])}).', B.big2('m6_3a', '', 'm6_3a — 2511은 목도리와 눈물, 2.1은 둘 다 없음'),
          [('작화선생', '설명', '감기 장면에서 목도리가 빠지면 그냥 찡그린 박사님이에요. 소품이 이야기를 하거든요.'), ('박사', '머쓱', '…찡그린 박사라니. 아무튼 문장 뒤쪽의 작은 지시는 약해지기 쉽습니다.'), ('주판봇', '반짝', '목도리는 제가 짜 드릴게요!'), ('초파리', '설명', '문장 앞쪽에 넣는 게 더 빨라.')],
          '인물 생김새를 맞추는 데 힘이 쏠리면 문장 뒤쪽 지시가 약해집니다.', '소품은 문장 앞쪽 다섯 줄 안에 넣고, 한 그림에 소품은 하나만 둡니다.'),
        L(5, '표정과 얼굴색이 흔들린다', f'외치는 표정이 찡그림 정도로 약해지고(m6_2a), 얼굴색이 어둡게 나온 그림이 {C["face_color"]}쌍 있었습니다({ex(LIM["face_color"])}).', B.big2('m6_2a', '', 'm6_2a — 2511은 크게 외침, 2.1은 이를 악문 정도'),
          [('작화선생', '반짝', '외침은 입이 세로로 크게 열리고 눈썹이 확 올라가요. 2.1 그림은 그 직전에서 멈췄네요.'), ('박사', '설명', '참고 그림의 기본 표정이 남아 문장의 표정을 누른 것으로 보입니다.'), ('주판봇', '충격', '이렇게요?! (화면이 번쩍)'), ('초파리', '멍', '…넌 화면이 얼굴이라 쉽잖아.')],
          '참고 그림의 기본 표정이 강하게 남습니다.', '“참고 그림의 표정과 자세는 무시”를 적고, 표정은 눈·입 모양으로 구체적으로 씁니다.'),
        L(6, '편집하면 잡티가 생긴다', '만든 그림을 바탕으로 표정만 바꿀 때 종이 질감과 거친 선이 생겼습니다.', one('assets/img/qwen21_test/cmp_haru_angry.webp', 'cmp_haru_angry — 2.1 편집 결과, 바탕에 종이 질감 같은 잡티', '2.1 편집 · cmp_haru_angry'),
          [('작화선생', '땀', '복사기로 여러 번 복사한 그림 같죠? 바탕이 지저분해졌어요.'), ('박사', '설명', '바탕 그림 크기와 출력 크기가 다르면 늘리고 줄이는 과정에서 잡티가 생깁니다.'), ('초파리', '생각', '크기를 그대로 두고 “같은 선·같은 바탕 유지”를 적으면 돼.')],
          '크기를 늘리고 줄이는 과정에서 잡티가 생깁니다.', '바탕 그림 크기를 그대로 쓰고(<code>keep_ref_size</code>), “같은 선·같은 바탕 유지” 줄을 넣습니다. 실행 파일에 반영했고, 고친 뒤의 그림은 아직 다시 만들지 않았습니다.'),
        L(7, '글자를 지우지 못한다', '“글자 없음”을 넣어도 책장·종이에 글자 같은 자국이 남았습니다.', one('assets/img/qwen21_test/t21.webp', 't21 — 2.1 시험 그림, 책장 쪽에 글자 같은 자국', '2.1 시험 · t21'),
          [('작화선생', '생각', '책장을 그리면 책등에 뭔가 쓰고 싶어지는 건 그림쟁이도 마찬가지예요.'), ('박사', '설명', '책·종이·칠판 같은 낱말이 글자를 함께 부릅니다.'), ('주판봇', '반짝', '그럼 제가 글자를 다 지워 드릴게요. 주판알로 문질러서!'), ('초파리', '멍', '칠판은 비워 두고, 글은 페이지에서 따로 쓰자.')],
          '책·종이·칠판 같은 낱말이 글자를 부릅니다.', '칠판·종이는 비워 두고, 글이 필요하면 페이지에서 겹쳐 씁니다. 글이 중요하면 GPT로 보냅니다.'),
        L(8, '같은 문장도 매번 다르다', '같은 조건에서 시드만 다른 후보 2장의 품질 차이가 컸습니다(참고 그림을 바꾼 보조 판의 후보 1·2).', '<div class="big2"><div><img loading="lazy" src="assets/img/qwen21_altref/m1_1b.webp" alt="m1_1b 후보 1 — 같은 인물이 위아래로 두 번 나옴"><div class="lb">후보 1</div></div><div><img loading="lazy" src="assets/img/qwen21_altref/m1_1b__v2.webp" alt="m1_1b 후보 2 — 한 명만 나옴"><div class="lb">후보 2</div></div></div>',
          [('작화선생', '기쁨', '같은 사람이 그려도 매번 조금씩 달라요. 그래서 그림쟁이는 여러 장 그려 놓고 골라요.'), ('박사', '설명', '그림은 무작위 잡음에서 출발합니다. 시드가 바뀌면 출발점이 바뀌어요.'), ('주판봇', '뿌듯', '그럼 백 장 뽑아서 고르죠! 공짜니까!'), ('초파리', '생각', '고르는 시간은 공짜가 아니야. 두세 장이면 충분해.')],
          '시드가 바뀌면 처음 잡음이 바뀌어 결과도 바뀝니다.', '후보를 2~3장 뽑아 고르고, 고른 시드를 기록합니다.'),
        L(9, '작업대와 시간에 묶인다', f'16GB에서는 서버 두 개를 동시에 켤 수 없고, 장당 평균 {S21["mean"]}초가 걸립니다. 참고 그림이 1장 늘면 약 {round(S21["two"]-S21["one"])}초가 더 붙습니다.', tpanel,
          [('박사', '설명', '파일 합이 작업대보다 커서 번갈아 올리고(1부), 참고 그림도 글 이해 모델이 읽어야 합니다.'), ('작화선생', '기쁨', '그림 마감 전에 시간 계산부터! 아래 실험판으로 꾸러미 시간을 미리 재 보세요.'), ('주판봇', '반짝', '400장에 후보 3장이면… 주판이 뜨거워요.')],
          '파일 합이 작업대보다 크고, 참고 그림도 읽어야 합니다.', '꾸러미를 엔진별로 나눠 돌리고, 참고 그림은 필요한 만큼만 붙입니다.'),
        L(10, '라이선스가 용도를 정한다', '2.1은 Qwen Research License로 연구·평가 목적에 한합니다. 2511은 Apache 2.0입니다.', '',
          [('박사', '설명', '모델을 만든 곳이 배포 조건을 다르게 정했습니다. 판단이 필요하면 원문을 직접 보세요.'), ('작화선생', '설명', '그림 실력과는 상관없는 한계지만, 제일 먼저 확인할 한계예요.'), ('주판봇', '땀', '그림이 예쁘면 팔아도 되는 거 아니었어요?'), ('초파리', '멍', '아니야.')],
          '모델마다 배포 조건이 다릅니다.', '상업용 그림은 2511 또는 GPT로 만들고, 2.1은 비상업 해설·평가에 씁니다.'),
    ])
    body = f'''<div class="cover">표지</div><h1>3부 · 로컬의 한계 10가지</h1><p class="lead">2부의 124쌍에서 실제로 나온 문제를 모았습니다. 작화선생은 “그림에서 무엇이 어색한가”를, 박사는 “왜 그렇게 되나”를 말합니다.</p>
{B.three('로컬 그림에서 반복해서 막히는 곳 10가지', '막히는 곳을 알면 다시 뽑을지, 문장을 고칠지, GPT로 보낼지 바로 정할 수 있습니다', '그림 검수와 꾸러미 문장 고치기', B.ABBR)}
<section id="task"><h2>오늘의 과제</h2>{T([('하루', '생각', '이상한 그림들, 그냥 다시 뽑으면 되지 않을까요?'), ('주판봇', '반짝', '열 번 뽑으면 하나는 맞겠죠! 확률은 제 전공입니다.'), ('작화선생', '설명', '그림쟁이는 지우개질하기 전에 왜 틀렸는지부터 봐요.'), ('박사', '기쁨', '한계마다 원인과 줄이는 법을 짝지어 봅시다.')])}</section>
<section id="map"><h2>문제 지도 — 어떤 문제가 얼마나 나왔나</h2>{cmap}</section>
<section id="limits"><h2>한계 10가지</h2>{cards}
{aibox('AI가 “로컬 모델은 참고 그림을 붙이면 더 정확해진다”고 했습니다. 이 편의 결과와 맞나요?', '<p>반만 맞습니다. 생김새(머리색·안경)는 정확해졌지만, 설정 시트를 붙이면 2511은 화풍을, 2.1은 배치를 베꼈습니다(한계 1).</p>')}
{box('주의할 점', '<p>원인 설명은 이 서버에서 본 결과를 바탕으로 한 추정입니다. 모델 안에서 실제로 무엇이 일어나는지 확인한 것은 아닙니다.</p>')}
{B.quiz('같은 인물이 여러 번 나오는 문제를 줄이는 가장 직접적인 방법은?', ['단계 수 늘리기', '설정 시트 대신 한 명만 있는 전신 그림을 참고로 쓰기', '그림 크기 키우기'], 1, '시트의 여러 모습 배치를 따라 그리는 것이 원인이므로 참고 그림을 바꿉니다.')}
{B.quiz('편집할 때 잡티를 줄이는 방법은?', ['바탕 그림 크기를 그대로 쓰기', '후보를 줄이기', '참고 그림을 늘리기'], 0, '크기를 늘리고 줄이는 과정에서 잡티가 생기므로 크기를 맞춥니다.')}</section>
<section id="sum"><h2>정리</h2><div class="tblwrap"><table class="tbl"><tr><th>묶음</th><th>한계</th><th>먼저 할 일</th></tr>
<tr><td>참고 그림</td><td>1 시트 따라 그림 · 2 구도 · 3 몸 잘림 · 5 표정</td><td>한 명짜리 전신 참고 그림으로 바꾸기</td></tr><tr><td>문장</td><td>4 소품 · 7 글자</td><td>중요한 지시는 앞쪽에, 글자는 페이지에서</td></tr>
<tr><td>도구</td><td>6 잡티 · 8 매번 다름 · 9 시간</td><td>크기 맞추기, 후보 여러 장, 꾸러미 나누기</td></tr><tr><td>용도</td><td>10 라이선스</td><td>상업용은 2511·GPT</td></tr></table></div>
{T([('박사', '기쁨', '한계를 알았으니, 이제 그림마다 어디로 보낼지 정해 봅시다.'), ('작화선생', '반짝', '그림마다 맞는 화실이 있어요. <a href="04_choose.html">4부로</a>')])}</section>'''
    B.page('03_limits.html', '3부 · 로컬의 한계 10가지', '1:1 비교 124쌍에서 나온 로컬 그림의 한계 10가지를 문제 지도와 작화선생·박사 해설로 보는 페이지', body,
           [('Concept', '참고 그림 베끼기', '2511은 화풍, 2.1은 배치를 따라 그림'), ('Method', '로컬 전용 참고 그림', '한 명만 있는 전신·바스트 그림'), ('Method', '구도만 바꾸기', '전신 한 장을 붙여 바스트를 만듦'), ('Concept', '라이선스', '2.1은 연구·평가 목적'), ('OpenQuestion', '원인 추정', '모델 내부에서 확인한 것은 아님')])

# ======================================================================== 4부
def part4():
    B.QN[0] = 0
    tree = '''<div class="panel" id="p-tree"><div class="ttl">애니메이션 · 이 그림은 어디로? (판정 흐름도)</div>
<div class="ctrl env"><label><input type="checkbox" name="com"> 상업용으로 쓴다</label></div>
<div class="ctrl me"><label>인물 수 <select name="p"><option>1</option><option>2</option><option>3</option><option>4</option></select></label><label>참고 그림 <select name="r"><option>1</option><option>2</option><option>3</option><option>4</option></select></label>
<label><input type="checkbox" name="txt"> 그림 속 글자가 꼭 필요</label><label><input type="checkbox" name="cnt"> 개수가 정확해야 함</label><label><input type="checkbox" name="pix"> 16비트 픽셀 표지</label></div>
<svg viewBox="0 0 960 300" class="flowsvg" role="img" aria-label="용도, 인물 수, 글자와 개수를 차례로 묻는 판정 흐름도">
<g class="tn" id="tq1"><rect x="20" y="20" width="200" height="56" rx="12"/><text x="120" y="54" text-anchor="middle">① 상업용인가?</text></g>
<g class="tn" id="tq2"><rect x="270" y="20" width="220" height="56" rx="12"/><text x="380" y="54" text-anchor="middle">② 인물 3명↑ · 참고 4장↑?</text></g>
<g class="tn" id="tq3"><rect x="540" y="20" width="220" height="56" rx="12"/><text x="650" y="54" text-anchor="middle">③ 글자·개수·픽셀 표지?</text></g>
<g class="tn end" id="tgpt"><rect x="560" y="200" width="180" height="60" rx="14"/><text x="650" y="236" text-anchor="middle">GPT</text></g>
<g class="tn end" id="t21"><rect x="790" y="20" width="150" height="56" rx="14"/><text x="865" y="54" text-anchor="middle">로컬 2.1</text></g>
<g class="tn end" id="t25"><rect x="790" y="120" width="150" height="56" rx="14"/><text x="865" y="154" text-anchor="middle">로컬 2511</text></g>
<path class="te" id="e12" d="M220 48 L270 48"/><path class="te" id="e23" d="M490 48 L540 48"/><path class="te" id="e3a" d="M760 48 L790 48"/><path class="te" id="e3b" d="M760 60 C 780 100, 780 140, 790 148"/>
<path class="te" id="e2g" d="M380 76 C 380 200, 480 230, 560 230"/><path class="te" id="e3g" d="M650 76 L650 200"/>
<text x="232" y="40" class="tl">아니면</text><text x="500" y="40" class="tl">아니면</text><text x="388" y="170" class="tl">예</text><text x="658" y="150" class="tl">예</text><text x="770" y="118" class="tl">상업용</text></svg>
<div class="readout" id="tree-out"></div><div class="talk" id="tree-talk"></div></div>'''
    s1 = sec(1, '먼저 용도를 묻는다', ['기준: 상업용인가', '일상: 빌린 책'],
        box('왜 용도가 먼저인가', '<p>그림이 아무리 좋아도 쓸 수 없는 곳에 쓰면 문제가 됩니다. 그래서 가장 먼저 “상업용인가”를 묻습니다. 상업용이면 2.1은 빼고 2511이나 GPT에서 고릅니다. <b>쉽게 말하면</b> 도서관 책은 읽을 수는 있어도 팔 수는 없습니다.</p>', 'teal')
        + T([('박사', '생각', '판매용 포스터를 2.1로 만들어도 될까요?'), ('작화선생', '반짝', '그림만 보면 2.1이 선이 예뻐서 탐나죠.'), ('주판봇', '반짝', '예쁘면 팔아야죠! 제가 가격표도 붙일게요.'), ('초파리', '멍', '라이선스 먼저. 2.1은 연구·평가 목적이야.'), ('주판봇', '머쓱', '…가격표 다시 떼겠습니다.')])
        + box('풀이', '<p>① 용도가 첫 번째 거름망입니다. ② 그다음 인물 수·글자·개수를 봅니다. ③ 작업 요령: 꾸러미 줄마다 용도를 적어 두세요.</p>', 'blue')
        + aibox('AI가 “오픈소스니까 어디든 써도 된다”고 했습니다. 맞을까요?', '<p>아닙니다. 공개되어 있어도 라이선스마다 허용 범위가 다릅니다. 2.1은 연구·평가 목적에 한합니다.</p>')
        + box('주의할 점', '<p>이 페이지는 법률 판단을 하지 않습니다. 판단은 라이선스 원문을 보고 하세요.</p>')
        + B.quiz('판매용 그림에 쓸 수 있는 조합은?', ['2.1', '2511 또는 GPT', '아무거나'], 1, '2.1은 연구·평가 목적에 한합니다.'))
    s2 = sec(2, '인물 수·글자·개수로 거른다', ['기준: 3명 이상, 글자, 개수', '일상: 짐 크기로 택배 고르기'],
        box('왜 이 세 가지인가', '<p>3부의 한계는 특정 장면에서 반복됩니다. 인물이 많을 때, 글자가 필요할 때, 개수가 정확해야 할 때입니다. 그래서 이런 장면은 처음부터 GPT로 보냅니다. <b>쉽게 말하면</b> 큰 짐은 처음부터 화물 택배로 보냅니다.</p>', 'teal')
        + T([('작화선생', '설명', '인물이 셋 넘으면 얼굴이 서로 섞이기 쉬워요. 그림쟁이도 단체 그림이 제일 어려워요.'), ('박사', '설명', '로컬은 참고 그림을 많이 붙일수록 느려지고, 시트 베끼기도 늘었습니다(3부 한계 1·9).'), ('주판봇', '반짝', '공짜니까 다 로컬로! 단체 사진도!'), ('초파리', '생각', '흐름도에 넣어 봐. 인물 4명이면 어디로 가는지.'), ('주판봇', '충격', '…GPT로 가네요.')])
        + tree
        + box('풀이', '<p>① 상업용·인물 3명 이상·참고 그림 4장 이상·글자·정확한 개수·픽셀 표지는 GPT 쪽입니다. ② 나머지 1~2명 장면은 로컬 2.1이 비용 없이 충분합니다. ③ 작업 요령: 로컬로 보낼 때는 한 명짜리 참고 그림을 씁니다.</p>', 'blue')
        + aibox('AI가 “인물 4명 장면도 로컬로 여러 번 뽑으면 된다”고 했다면?', '<p>뽑을 수는 있지만 얼굴이 섞이기 쉽고 검수 시간이 더 듭니다. 처음부터 GPT로 보내는 편이 빠릅니다.</p>')
        + box('주의할 점', '<p>기준은 이 서버·이 두 엔진에서 본 결과로 정한 예시입니다. 모델이 바뀌면 다시 확인하세요.</p>')
        + B.quiz('로컬 2.1로 보내기 좋은 장면은?', ['인물 1명, 글자 없음, 비상업', '인물 4명 단체 그림', '글자가 많은 칠판'], 0, '1~2명, 글자 없음, 비상업 장면이 로컬에 맞습니다.'))
    body = f'''<div class="cover">표지</div><h1>4부 · 언제 로컬, 언제 GPT</h1><p class="lead">3부의 한계를 거꾸로 쓰면 도구를 고르는 기준이 됩니다.</p>
{B.three('그림마다 로컬과 GPT 중 어디로 보낼지 정하는 기준', '잘못 보내면 다시 뽑고 검수하는 시간이 더 듭니다', '그림 꾸러미의 줄마다 엔진을 적을 때', B.ABBR)}
<section id="task"><h2>오늘의 과제</h2>{T([('박사', '기쁨', '다음 편 그림 40장을 어디로 보낼지 정해 봅시다.'), ('주판봇', '반짝', '전부 로컬! 공짜는 진리입니다.'), ('작화선생', '설명', '공짜 물감이라도 그림에 안 맞으면 결국 다시 그려요.'), ('초파리', '설명', '용도부터 거르고, 그다음 장면을 봐.')])}</section>
{s1}{s2}
<section id="sum"><h2>정리 — 고르는 순서</h2><ol><li>상업용이면 2.1 제외 → 2511 또는 GPT</li><li>인물 3명 이상·참고 그림 4장 이상 → GPT</li><li>그림 속 글자·정확한 개수·16비트 픽셀 표지 → GPT</li><li>나머지 → 로컬 2.1 (한 명짜리 참고 그림, 후보 2~3장)</li></ol>
{T([('박사', '기쁨', '직접 골라 봐야 손에 익습니다.'), ('작화선생', '반짝', '주문서가 쌓여 있어요. <a href="practice/index.html">실전 연습장으로</a>')])}</section>'''
    B.page('04_choose.html', '4부 · 언제 로컬, 언제 GPT', '용도·인물 수·글자·개수로 로컬과 GPT를 고르는 판정 흐름도 애니메이션', body,
           [('Method', '도구 고르기 순서', '용도 → 인물 수 → 글자·개수'), ('Application', '꾸러미 엔진 표기', '줄마다 engine 값'), ('Analogy', '택배 고르기', '짐 크기로 택배 종류를 고름')])

def build():
    part2(); part3(); part4()
