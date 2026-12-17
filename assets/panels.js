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
function talk(n,f,t){return '<div class="line"><img src="../assets/chars/'+f+'_e01.webp" alt="'+n+'"><div class="bub"><b>'+n+'</b>'+t+'</div></div>'}
$$('[data-v]',pp).forEach(function(b){b.onclick=function(){var x=O[i],d=decide(x.o),me=b.dataset.v;var ok=me===d.to||(x.o.com&&me!=='21'&&d.to!=='gpt');
var nm={gpt:'GPT',21:'로컬 2.1',25:'로컬 2511'};$('#pr-out').innerHTML=(ok?'<span class="good">좋은 선택</span>':'<span class="bad">다시 생각해 봐요</span>')+' · 기준 답: '+nm[d.to]+(x.o.com&&d.to==='25'?' (GPT도 가능)':'')+'<br>'+(d.why.join(' · ')||'1~2명, 글자 없음, 비상업');
$('#pr-talk').innerHTML=talk('박사','doctor',ok?'이유까지 말할 수 있으면 완벽합니다.':'3부의 한계 중 어디에 걸리는지 보세요.')+talk('주판봇','jupanbot','공짜인 로컬로 다 보내면 안 되나요?')+talk('초파리','fruitfly','다시 뽑고 검수하는 시간도 비용이에요.');
if(ok&&x.o.com)done.m1=1;if(ok&&+x.o.p>=3)done.m2=1;if(ok&&me==='21')done.m3=1;['m1','m2','m3'].forEach(function(m){$('#'+m).classList.toggle('ok',!!done[m])});window.MISSIONS=done}});
$('#pr-next').onclick=function(){i=(i+1)%O.length;show()};show()}
})();
