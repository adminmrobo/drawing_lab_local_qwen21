/* 로컬 그림편 실험 패널 — 외부 라이브러리 없음 */
(function(){
var L=window.LAB||{};var $=function(s,r){return (r||document).querySelector(s)};var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function val(p,n){var e=$('[name="'+n+'"]',p);if(!e)return null;return e.type==='checkbox'?e.checked:e.value}
function bind(p,f){$$('input,select',p).forEach(function(e){e.addEventListener('input',f);e.addEventListener('change',f)});f()}
/* 퀴즈 */
$$('.quiz').forEach(function(q){$$('button',q).forEach(function(b){b.onclick=function(){var ok=b.dataset.ok==='1';$('.fb',q).innerHTML=(ok?'<span class="good">맞아요.</span> ':'<span class="bad">다시 볼까요.</span> ')+q.dataset.exp}})});
/* 1부 메모리 */
var pm=$('#p-mem');if(pm)bind(pm,function(){var g=L.GBb,t=0;['unet','clip','vae'].forEach(function(k){if(val(pm,k))t+=g[k]});t=Math.round(t/1e7)/100;
var ok=t<=16;$('#mem-out').innerHTML='한꺼번에 올린 크기 <span class="big">'+t+'GB</span> / 16GB → '+(ok?'<span class="good">들어갑니다</span>':'<span class="bad">'+(Math.round((t-16)*100)/100)+'GB 넘칩니다</span>')+'<br>'+(ok?'이렇게 번갈아 올리면 그래픽 메모리 안에서 돌아갑니다.':'글 이해 모델을 쓰고 내린 뒤 그림 모델을 올리면 됩니다(ComfyUI가 자동으로 번갈아 올림).')});
/* 2부 갤러리 */
var pg=$('#p-gal');if(pg){var P=window.PAIRS,R=window.REFS;bind(pg,function(){var f=val(pg,'f'),c=val(pg,'c');
var s=P.filter(function(x){return (f==='all'||(f==='clean'?x.l.length===0:x.l.indexOf(f)>=0))&&(!c||R[x.k]===c)});
$('#gal-out').innerHTML='<span class="big">'+s.length+'</span>쌍 · 장당 평균 시간 2511 '+(s.length?(s.reduce(function(a,x){return a+x.t25},0)/s.length).toFixed(1):'-')+'초, 2.1 '+(s.length?(s.reduce(function(a,x){return a+x.t21},0)/s.length).toFixed(1):'-')+'초';
$('#gal').innerHTML=s.map(function(x){return '<div class="pairc"><div class="im"><img loading="lazy" src="assets/img/ref2511/'+x.k+'.webp" alt="'+x.k+' 2511"><img loading="lazy" src="assets/img/qwen21_same/'+x.k+'.webp" alt="'+x.k+' 2.1"></div><div class="lb"><span>2511</span><span>2.1</span></div><div class="cap"><b>'+x.k+'</b> · 요청: '+x.a+'</div></div>'}).join('')})}
/* 3부 시간 */
var pt=$('#p-time');if(pt)bind(pt,function(){var e=val(pt,'e'),n=+val(pt,'n')||0,r=val(pt,'r'),v=+val(pt,'v');var S=e==='21'?L.S21:L.S25;var per=r==='1'?S.one:S.two;var tot=n*v*per;
$('#time-out').innerHTML='계산: '+n+'장 × 후보 '+v+' × 장당 '+per+'초(실측 평균) = <span class="big">'+Math.round(tot/60)+'분</span> (약 '+(tot/3600).toFixed(1)+'시간)<br>첫 장은 모델을 올리느라 1~2분 더 걸립니다.'});
/* 4부 고르기 */
function decide(o){var w=[];if(o.com)w.push('상업용 → 2.1 제외');if(+o.p>=3)w.push('인물 3명 이상 → 얼굴이 섞이기 쉬움');if(+o.r>=4)w.push('참고 그림 4장 이상');if(o.txt)w.push('그림 속 글자 → 로컬은 글자 자국');if(o.cnt)w.push('정확한 개수 → 로컬은 소품을 빠뜨림');if(o.pix)w.push('픽셀 표지 → 로컬은 픽셀 크기가 고르지 않음');
var gpt=+o.p>=3||+o.r>=4||o.txt||o.cnt||o.pix;return {to:gpt?'gpt':(o.com?'25':'21'),why:w}}
var pc=$('#p-choose');if(pc)bind(pc,function(){var d=decide({com:val(pc,'com'),p:val(pc,'p'),r:val(pc,'r'),txt:val(pc,'txt'),cnt:val(pc,'cnt'),pix:val(pc,'pix')});
var nm={gpt:'GPT',21:'로컬 2.1',25:'로컬 2511'}[d.to];$('#choose-out').innerHTML='보낼 곳 <span class="big">'+nm+'</span><br>'+(d.why.length?d.why.join(' · '):'1~2명, 글자 없음, 비상업 → 로컬 2.1로 충분합니다. 한 명짜리 참고 그림을 쓰세요.')})
/* 연습장 */
var pp=$('#p-practice');if(pp){var O=[
{t:'하루 혼자, 웃는 바스트 그림. 해설 사이트 본문용(비상업).',o:{p:1,r:1}},
{t:'판매용 스티커에 넣을 모아 전신 그림. 글자 없음.',o:{p:1,r:1,com:1}},
{t:'하루·모아·시아·박사가 함께 있는 단체 장면.',o:{p:4,r:4}},
{t:'칠판에 “1부 요약” 글자가 크게 써 있어야 하는 장면.',o:{p:1,r:1,txt:1}},
{t:'시아가 차를 마시며 쉬는 장면. 해설 사이트용.',o:{p:1,r:1}},
{t:'목차 표지. 16비트 RPG 픽셀아트.',o:{p:3,r:3,pix:1}},
{t:'박사와 하루가 마주 보고 이야기하는 장면. 해설 사이트용.',o:{p:2,r:2}}],i=0,done={};
function show(){var x=O[i];$('#pr-no').textContent=(i+1)+' / '+O.length;$('#pr-order').innerHTML='<b>주문</b> '+x.t;$('#pr-out').textContent='보낼 곳을 누르세요.';$('#pr-talk').innerHTML=''}
function talk(n,f,t){return '<div class="line pop show"><img src="../assets/chars/'+f+'.webp" alt="'+n+'"><div class="bub"><span class="nm">'+n+'</span>'+t+'</div></div>'}
$$('[data-v]',pp).forEach(function(b){b.onclick=function(){var x=O[i],d=decide(x.o),me=b.dataset.v;var ok=me===d.to||(x.o.com&&me!=='21'&&d.to!=='gpt');
var nm={gpt:'GPT',21:'로컬 2.1',25:'로컬 2511'};$('#pr-out').innerHTML=(ok?'<span class="good">좋은 선택</span>':'<span class="bad">다시 생각해 봐요</span>')+' · 기준 답: '+nm[d.to]+(x.o.com&&d.to==='25'?' (GPT도 가능)':'')+'<br>'+(d.why.join(' · ')||'1~2명, 글자 없음, 비상업');
$('#pr-talk').innerHTML=ok?talk('박사','doctor_e16','좋습니다. 이유까지 말할 수 있으면 완벽해요.')+talk('작화선생','teacher_e01','그림에 맞는 화실을 골랐네요!')+talk('주판봇','jupanbot_e19','저도 맞혔어요! …아, 제가 고른 건 아니구나.'):talk('박사','doctor_e09','3부의 한계 중 어디에 걸리는지 보세요.')+talk('주판봇','jupanbot_e21','공짜 로컬로 다 보내면 안 되나요…')+talk('초파리','fruitfly_e09','다시 뽑고 검수하는 시간도 비용이야.');
if(ok&&x.o.com)done.m1=1;if(ok&&+x.o.p>=3)done.m2=1;if(ok&&me==='21')done.m3=1;['m1','m2','m3'].forEach(function(m){$('#'+m).classList.toggle('ok',!!done[m])});window.MISSIONS=done}});
$('#pr-next').onclick=function(){i=(i+1)%O.length;show()};show()}
})();
/* ===== 1부 애니메이션 ===== */
(function(){
var $=function(s,r){return (r||document).querySelector(s)};var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function line(x){return '<div class="line pop show"><img src="'+x.f+'" alt="'+x.n+'('+x.e+')"><div class="bub"><span class="nm">'+x.n+'</span>'+x.t+'</div></div>'}
/* 대화가 화면에 들어오면 한 줄씩 */
var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){$$('.pop',e.target).forEach(function(l,i){setTimeout(function(){l.classList.add('show')},RM?0:i*450)});io.unobserve(e.target)}})},{threshold:.2}):null;
$$('.talk.anim').forEach(function(t){if(io)io.observe(t);else $$('.pop',t).forEach(function(l){l.classList.add('show')})});
/* 여섯 단계 흐름 */
var pf=$('#p-flow');if(pf){var F=window.FLOW,i=0,tm=null,timers=[];
function show(k){i=(k+F.length)%F.length;$$('.fn',pf).forEach(function(g){g.classList.toggle('on',+g.dataset.i===i);g.classList.toggle('done',+g.dataset.i<i)});
var pk=$('.pk',pf);pk.setAttribute('cx',82+i*158);$('#fl-no').textContent=(i+1)+' / '+F.length;$('#fl-t').textContent=F[i].t;$('#fl-d').textContent=F[i].d;
timers.forEach(clearTimeout);timers=[];var box=$('#fl-talk');box.innerHTML='';F[i].who.forEach(function(x,j){timers.push(setTimeout(function(){box.insertAdjacentHTML('beforeend',line(x))},RM?0:j*700))})}
function play(on){clearInterval(tm);tm=null;$('#fl-play').classList.toggle('on',on);$('#fl-play').textContent=on?'❚❚ 멈춤':'▶ 자동 재생';if(on)tm=setInterval(function(){show(i+1)},4200)}
$('#fl-prev').onclick=function(){play(false);show(i-1)};$('#fl-next').onclick=function(){play(false);show(i+1)};$('#fl-play').onclick=function(){play(!tm)};
$$('.fn',pf).forEach(function(g){g.style.cursor='pointer';g.onclick=function(){play(false);show(+g.dataset.i)}});show(0);play(false)}
/* 잡음 → 그림 */
var pn=$('#p-noise');if(pn){var cv=$('#nz'),cx=cv.getContext('2d'),W=cv.width,H=cv.height;
var tg=document.createElement('canvas');tg.width=W;tg.height=H;var g=tg.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,W,H);
g.fillStyle='#e58fb0';g.beginPath();g.arc(120,92,58,0,7);g.fill();g.beginPath();g.arc(64,46,22,0,7);g.arc(176,46,22,0,7);g.fill();
g.fillStyle='#ffe0cc';g.beginPath();g.ellipse(120,104,40,44,0,0,7);g.fill();g.fillStyle='#24356e';g.fillRect(112,50,16,40);
g.fillStyle='#b9a2e0';g.beginPath();g.moveTo(60,300);g.quadraticCurveTo(70,170,120,160);g.quadraticCurveTo(170,170,180,300);g.fill();g.fillStyle='#f4f6f8';g.fillRect(70,190,22,110);g.fillRect(148,190,22,110);
g.fillStyle='#2b3a8f';g.beginPath();g.arc(104,104,6,0,7);g.arc(136,104,6,0,7);g.fill();g.strokeStyle='#b0445f';g.lineWidth=3;g.beginPath();g.arc(120,120,10,.2,2.9);g.stroke();
var T=g.getImageData(0,0,W,H).data;
function rnd(s){return function(){s=(s*1103515245+12345)&2147483647;return s/2147483647}}
function draw(st,seed){var r=rnd(seed*7+1),img=cx.createImageData(W,H),d=img.data,t=st/25;var bl=Math.max(1,Math.round(40*Math.pow(1-t,1.6)));
var nz=new Float32Array(W*H*3);for(var k=0;k<nz.length;k++)nz[k]=r()*255;
for(var y=0;y<H;y++)for(var x=0;x<W;x++){var bx=Math.floor(x/bl)*bl+(bl>>1),by=Math.floor(y/bl)*bl+(bl>>1);bx=Math.min(W-1,bx);by=Math.min(H-1,by);var ti=(by*W+bx)*4,o=(y*W+x)*4,ni=(y*W+x)*3,a=Math.min(1,1-Math.pow(1-t,2.2));
for(var c=0;c<3;c++)d[o+c]=T[ti+c]*a+nz[ni+c]*(1-a);d[o+3]=255}
cx.putImageData(img,0,0);var ph=st===0?'잡음만 있음 — 시드가 이 무늬를 정합니다':st<=5?'큰 덩어리가 생김 — 여기서 구도(머리와 몸의 자리)가 정해집니다':st<=15?'윤곽이 드러남 — 머리 모양·옷 색이 보입니다':st<25?'세부를 다듬는 중 — 눈·입이 또렷해집니다':'완성';
$('#nz-out').innerHTML='<span class="big">'+st+' / 25단계</span><br>'+ph+'<br><span class="lead">시드를 바꾸면 처음 잡음 무늬가 달라집니다. 같은 시드는 같은 무늬입니다.</span>'}
function cur(){draw(+$('[name=st]',pn).value,+$('[name=seed]',pn).value||0)}
$$('input',pn).forEach(function(e){e.addEventListener('input',cur)});var pt=null;
$('#nz-play').onclick=function(){clearInterval(pt);var s=0;$('[name=st]',pn).value=0;cur();if(RM){$('[name=st]',pn).value=25;cur();return}pt=setInterval(function(){s++;$('[name=st]',pn).value=s;cur();if(s>=25)clearInterval(pt)},260)};cur()}
/* 메모리 막대 */
var pm=$('#p-mem2');if(pm){var L=window.LAB,Gb=L.GBb,sc=800/16,mode='swap',mt=[];
function gb(k){return Gb[k]/1e9}
function set(c,u,v,lab,msg){var x=20;[['clip',c],['unet',u],['vae',v]].forEach(function(p){var w=p[1]?gb(p[0])*sc:0,r=$('#mb-'+p[0]);r.setAttribute('x',x);r.setAttribute('width',w);x+=w});
var tot=(c?gb('clip'):0)+(u?gb('unet'):0)+(v?gb('vae'):0);$('#mb-lab').textContent=lab;$('#mem2-out').innerHTML='지금 올라간 크기 <span class="big '+(tot>16?'bad':'good')+'">'+tot.toFixed(2)+'GB</span> / 16GB · '+msg}
var SW=[[1,0,0,'① 글 이해 모델만 올림','문장과 참고 그림을 숫자로 바꿉니다.'],[0,0,0,'② 글 이해 모델을 내림','다 읽었으니 책상에서 치웁니다.'],[0,1,1,'③ 그림 모델 + 색 되살리기','25단계를 그리고 색을 펼칩니다.'],[0,1,1,'④ 저장','작업대 안에서 끝났습니다.']];
var AL=[[1,1,1,'한꺼번에 세 파일','작업대를 넘칩니다. 넘친 만큼 느린 시스템 메모리를 빌리거나 멈춥니다.']];
function run(){mt.forEach(clearTimeout);mt=[];var S=mode==='swap'?SW:AL;S.forEach(function(s,j){mt.push(setTimeout(function(){set.apply(null,s)},RM?0:j*1300))})}
$$('[data-m]',pm).forEach(function(b){b.onclick=function(){mode=b.dataset.m;$$('[data-m]',pm).forEach(function(x){x.classList.toggle('on',x===b)});run()}});$('#mem-play').onclick=run;set(0,0,0,'재생을 누르세요','')}
/* 세 가지 길 */
var pw=$('#p-ways');if(pw){var K=[['qwen.ai에 접속해 계정만 있으면 바로. 가장 쉽습니다.','계정·API 키·짧은 코드가 필요합니다.','설치·모델 파일 약 17GB·그래픽카드가 필요합니다. 가장 손이 많이 갑니다.'],
['서비스 정책에 따릅니다.','장수만큼 요금이 붙습니다.','전기 요금 말고는 들지 않습니다.'],['문장·참고 그림이 Qwen 서버로 올라갑니다.','문장·참고 그림이 Model Studio로 올라갑니다.','내 컴퓨터 밖으로 나가지 않습니다.'],
['문장만 고칩니다.','문장과 정해진 설정값을 고칩니다.','단계 수·시드·크기·노드까지 모두 고칩니다.'],['서비스가 정한 최신 모델.','문서에 적힌 이름으로 고릅니다(예: qwen-image-2.0-pro, qwen-image-3.0-pro).','공개된 모델 파일만(2.1, 2511 등).']];
function upd(){var k=+$('[name=k]',pw).value;$('#ways-out').innerHTML='① 웹사이트 — '+K[k][0]+'<br>② API — '+K[k][1]+'<br>③ 로컬 — '+K[k][2]}
$('[name=k]',pw).onchange=upd;upd();var t0=null;
function anim(ts){if(!t0)t0=ts;var p=((ts-t0)/1800)%1;[['wd1','w1'],['wd2','w2'],['wd3','w3']].forEach(function(a){var path=document.getElementById(a[1]),L=path.getTotalLength(),pt=path.getPointAtLength(L*p);var c=document.getElementById(a[0]);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y)});if(!RM)requestAnimationFrame(anim)}
requestAnimationFrame(anim)}
/* 방 고르기 */
var pr=$('#p-room');if(pr){var eng='21',t0=null;
function upd(){$('#room21').classList.toggle('lit',eng==='21');$('#room25').classList.toggle('lit',eng==='2511');$('#room-out').innerHTML=eng==='21'?'주문서는 <b>8189</b>번 방(ComfyUI_21)으로 갑니다. 그림 모델 Qwen-Image-2.1 · 연구·평가 목적.':'주문서는 <b>8188</b>번 방(ComfyUI)으로 갑니다. 그림 모델 Qwen-Image-Edit-2511 · 상업용 가능(Apache 2.0).'}
$$('[data-e]',pr).forEach(function(b){b.onclick=function(){eng=b.dataset.e;$$('[data-e]',pr).forEach(function(x){x.classList.toggle('on',x===b)});upd()}});upd();
function anim(ts){if(!t0)t0=ts;var p=((ts-t0)/1500)%1,path=document.getElementById(eng==='21'?'r21':'r25'),L=path.getTotalLength(),pt=path.getPointAtLength(L*p);var c=document.getElementById('rdot');c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y);if(!RM)requestAnimationFrame(anim)}requestAnimationFrame(anim)}
})();
/* ===== 2~4부 애니메이션 ===== */
(function(){
var $=function(s,r){return (r||document).querySelector(s)};var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function mover(pairs,ms){var t0=null;function f(ts){if(!t0)t0=ts;var p=((ts-t0)/ms)%1;pairs.forEach(function(a){var path=document.getElementById(a[1]);if(!path)return;var L=path.getTotalLength(),pt=path.getPointAtLength(L*p),c=document.getElementById(a[0]);c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y)});if(!RM)requestAnimationFrame(f)}requestAnimationFrame(f)}
/* 1:1 조건 */
var pf=$('#p-fair');if(pf){mover([['fd1','fa1'],['fd2','fa2']],1800);var M={none:['1:1 비교 성립','#0f8f84','문장·참고 그림·시드가 두 엔진에 똑같이 들어갑니다. 달라진 점은 엔진 탓으로 볼 수 있습니다.'],
ref:['1:1 비교 깨짐','#c9302c','2.1에만 다른 참고 그림이 들어갑니다. 그림이 달라져도 엔진 때문인지 참고 그림 때문인지 가를 수 없습니다. (이 연구실이 처음에 한 실수)'],
txt:['1:1 비교 깨짐','#c9302c','2.1에만 다른 문장이 들어갑니다. 수위 줄 하나만 바꿔도 결과가 달라질 수 있습니다.']};
$$('[data-c]',pf).forEach(function(b){b.onclick=function(){$$('[data-c]',pf).forEach(function(x){x.classList.toggle('on',x===b)});var m=M[b.dataset.c];var g=$('#fr-badge');g.textContent=m[0];g.setAttribute('fill',m[1]);$('#fa2').style.stroke=b.dataset.c==='none'?'':'#f3a6a4';$('#fair-out').innerHTML=m[2]}});$('[data-c=none]',pf).click()}
/* 밀어서 비교 */
var pw=$('#p-wipe');if(pw&&window.PAIRS){var sel=$('[name=k]',pw),P=window.PAIRS;var pick=['m1_2a','m2_3a','m6_2a','m1_3a','m3_1a','m6_3a','d9_3a','m4_2a','d3_3b','m9_3a'];
sel.innerHTML=pick.map(function(k){var x=P.filter(function(p){return p.k===k})[0];return '<option value="'+k+'">'+k+' · '+x.a.slice(0,28)+'</option>'}).join('');
function upd(){var k=sel.value,x=P.filter(function(p){return p.k===k})[0],v=+$('[name=x]',pw).value;$('#wp-a').src='assets/img/ref2511/'+k+'.webp';$('#wp-a').alt=k+' 2511';$('#wp-b').src='assets/img/qwen21_same/'+k+'.webp';$('#wp-b').alt=k+' 2.1';
$('#wp-top').style.clipPath='inset(0 0 0 '+v+'%)';$('#wp-bar').style.left=v+'%';$('#wipe-out').innerHTML='<b>'+k+'</b> 요청: '+x.a+'<br>왼쪽 '+v+'%는 2511, 오른쪽은 2.1 · 문제 분류: '+(x.l.length?x.l.map(function(t){return {sheet:'같은 인물 여러 번',cut_float:'몸 잘림',prop_drop:'소품 빠짐',face_color:'얼굴색',color_swatch:'색 견본'}[t]}).join(', '):'없음')}
sel.onchange=upd;$('[name=x]',pw).oninput=upd;upd();
var w=$('#wipe'),drag=false;function mv(e){if(!drag)return;var r=w.getBoundingClientRect(),cx=(e.touches?e.touches[0].clientX:e.clientX);$('[name=x]',pw).value=Math.max(0,Math.min(100,Math.round((cx-r.left)/r.width*100)));upd()}
w.addEventListener('pointerdown',function(e){drag=true;mv(e)});window.addEventListener('pointerup',function(){drag=false});w.addEventListener('pointermove',mv)}
/* 채점 막대 */
var ps=$('#p-score');if(ps){var S=window.SCORE;$('#sc-bars').innerHTML=S.map(function(s){return '<div class="sbrow"><span class="sbn">'+s.n+'</span><div class="sbt"><div class="sb s25" data-w="'+s.a/5*100+'"><span>2511 '+s.a+'</span></div><div class="sb s21" data-w="'+s.b/5*100+'"><span>2.1 '+s.b+'</span></div></div></div>'}).join('');
function grow(){$$('.sb',ps).forEach(function(b,i){setTimeout(function(){b.style.width=b.dataset.w+'%'},RM?0:i*180)})}
if('IntersectionObserver' in window){var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){grow();o.disconnect()}},{threshold:.3});o.observe(ps)}else grow()}
/* 시간 달리기 */
var pr=$('#p-race');if(pr){var R=window.RACE;function go(){var k=$('[name=r]',pr).value,a=R[k][0],b=R[k][1],mx=Math.max(a,b),dur=RM?0:4000;
[['#car25',a,'#t25'],['#car21',b,'#t21']].forEach(function(c){var el=$(c[0]);el.style.transition='none';el.style.left='0%';el.offsetWidth;el.style.transition='left '+(dur*c[1]/mx)+'ms linear';el.style.left='calc(100% - 28px)';$(c[2]).textContent='';setTimeout(function(){$(c[2]).textContent=c[1]+'초'},dur*c[1]/mx)});
setTimeout(function(){$('#race-out').innerHTML='2511 '+a+'초 · 2.1 '+b+'초 → '+(a>b?'2.1이 '+(a-b).toFixed(1)+'초 빠름':'2511이 '+(b-a).toFixed(1)+'초 빠름')+'. 단계 수가 6배 넘게 많아도 시간은 비슷합니다.'},dur)}
$('#race-go').onclick=go;$('[name=r]',pr).onchange=go;if('IntersectionObserver' in window){var o2=new IntersectionObserver(function(es){if(es[0].isIntersecting){go();o2.disconnect()}},{threshold:.4});o2.observe(pr)}else go()}
/* 도넛 */
var pc=$('#p-cause');if(pc){var D=window.DONUT.items,tot=D.reduce(function(a,x){return a+x[1]},0),svg=$('#dn'),a0=-Math.PI/2,s='';var INFO=[['한계 1','설정 시트의 여러 모습 배치를 따라 그렸습니다.'],['한계 3','구도 지시와 전신 참고 그림이 부딪쳤습니다.'],['한계 4','문장 뒤쪽의 작은 지시가 약해졌습니다.'],['한계 5','참고 그림 쪽 색·표정이 남았습니다.']];
D.forEach(function(x,i){var a1=a0+x[1]/tot*Math.PI*2,r=110,ri=62,cx=130,cy=130,lg=(a1-a0)>Math.PI?1:0;var p='M'+(cx+r*Math.cos(a0))+' '+(cy+r*Math.sin(a0))+'A'+r+' '+r+' 0 '+lg+' 1 '+(cx+r*Math.cos(a1))+' '+(cy+r*Math.sin(a1))+'L'+(cx+ri*Math.cos(a1))+' '+(cy+ri*Math.sin(a1))+'A'+ri+' '+ri+' 0 '+lg+' 0 '+(cx+ri*Math.cos(a0))+' '+(cy+ri*Math.sin(a0))+'Z';
s+='<path d="'+p+'" fill="'+x[2]+'" class="dseg" data-i="'+i+'" style="animation-delay:'+(i*.25)+'s"/>';a0=a1});
s+='<text x="130" y="126" text-anchor="middle" class="dnum">'+tot+'</text><text x="130" y="150" text-anchor="middle" class="dlab">문제 표시 수</text>';svg.innerHTML=s;
$('#dn-leg').innerHTML=D.map(function(x,i){return '<div class="leg" data-i="'+i+'"><i style="background:'+x[2]+'"></i>'+x[0]+' <b>'+x[1]+'</b>쌍</div>'}).join('');
function pick(i){$('#dn-out').innerHTML='<b>'+D[i][0]+' · '+D[i][1]+'쌍</b> → '+INFO[i][0]+': '+INFO[i][1]+' <a href="#l'+INFO[i][0].replace('한계 ','')+'">카드로 가기</a>';$$('.dseg',pc).forEach(function(p){p.classList.toggle('dim',+p.dataset.i!==i)})}
$$('.dseg,.leg',pc).forEach(function(e){e.style.cursor='pointer';e.onclick=function(){pick(+e.dataset.i)}})}
/* 판정 흐름도 */
var pt=$('#p-tree');if(pt){var TT=[];function v(n){var e=$('[name="'+n+'"]',pt);return e.type==='checkbox'?e.checked:+e.value}
function line(n,f,t){return '<div class="line pop show"><img src="assets/chars/'+f+'.webp" alt="'+n+'"><div class="bub"><span class="nm">'+n+'</span>'+t+'</div></div>'}
function upd(){var com=v('com'),many=v('p')>=3||v('r')>=4,hard=v('txt')||v('cnt')||v('pix');var on=['tq1'],ed=[],end,why;
if(many){on.push('tq2');ed=['e12','e2g'];end='tgpt';why='인물이 많거나 참고 그림이 많아 얼굴이 섞이기 쉽습니다(3부 한계 1·9).'}
else if(hard){on.push('tq2','tq3');ed=['e12','e23','e3g'];end='tgpt';why='글자·개수·픽셀 표지는 로컬이 약한 장면입니다(3부 한계 4·7).'}
else{on.push('tq2','tq3');ed=['e12','e23',com?'e3b':'e3a'];end=com?'t25':'t21';why=com?'상업용이라 2.1은 빼고 2511로 갑니다(한계 10). GPT도 됩니다.':'1~2명, 글자 없음, 비상업 → 로컬 2.1로 충분합니다.'}
TT.forEach(clearTimeout);TT=[];$$('.tn',pt).forEach(function(g){g.classList.remove('on','hit')});$$('.te',pt).forEach(function(e){e.classList.remove('on')});
on.forEach(function(id,i){TT.push(setTimeout(function(){$('#'+id).classList.add('on')},RM?0:i*300))});ed.forEach(function(id,i){TT.push(setTimeout(function(){$('#'+id).classList.add('on')},RM?0:i*300+150))});
TT.push(setTimeout(function(){$('#'+end).classList.add('hit')},RM?0:on.length*300));var nm={tgpt:'GPT',t21:'로컬 2.1',t25:'로컬 2511'}[end];
$('#tree-out').innerHTML='보낼 곳 <span class="big">'+nm+'</span><br>'+why;
$('#tree-talk').innerHTML=end==='tgpt'?line('주판봇','jupanbot_e21','공짜 로컬이 아니라니… 지갑이 울어요.')+line('작화선생','teacher_e07','다시 그리는 시간이 더 비싸요. 이건 GPT 화실이 맞아요.'):end==='t21'?line('주판봇','jupanbot_e19','공짜다! 공짜!')+line('박사','doctor_e07','한 명짜리 참고 그림을 붙이고 후보 2~3장 뽑으세요.'):line('박사','doctor_e07','2511 방(8188)으로 보냅니다.')+line('초파리','fruitfly_e01','라이선스 확인 완료.')}
$$('input,select',pt).forEach(function(e){e.addEventListener('change',upd)});upd()}
})();
