(function(){
/* 그림마다 실제로 만든 도구를 꼬리표로 붙입니다. 규칙은 생성 기록(data/)과 검수 기록에 맞춥니다. */
var R=[["assets/img/qwen21_", "LOCAL · Qwen 2.1", "q21"], ["assets/img/ref2511/", "LOCAL · Qwen 2511", "q2511"], ["assets/img/cover/", "GPT 이미지 API", "gpt"]];
var css=".gen-badge{position:absolute;left:6px;top:6px;z-index:3;color:#fff;font:700 10.5px/1 system-ui,sans-serif;padding:4px 6px;border-radius:3px;letter-spacing:.02em;pointer-events:none;white-space:nowrap}.gen-badge.q21{background:#0f766e}.gen-badge.q2511{background:#7c3aed}.gen-badge.gpt{background:#1d4ed8}.gen-badge.gs{background:#b45309}";
var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
function lab(img){
  if(img.getAttribute("data-gen"))return;
  var s=img.getAttribute("src")||"",i,p,f,b;
  for(i=0;i<R.length;i++){if(new RegExp(R[i][0]).test(s))break}
  if(i===R.length)return;
  img.setAttribute("data-gen",R[i][1]);
  if(img.title==="")img.title="생성: "+R[i][1];
  f=img.closest("figure");
  if(f&&f.querySelector(".lbadge"))return; /* 이미 꼬리표가 있는 갤러리 */
  p=img.parentNode;if(!p||p.querySelector(":scope>.gen-badge"))return;
  if(getComputedStyle(p).position==="static")p.style.position="relative";
  b=document.createElement("span");b.className="gen-badge "+R[i][2];b.textContent=R[i][1];
  p.insertBefore(b,img.nextSibling);
}
function scan(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")lab(n);else n.querySelectorAll("img").forEach(lab)}
function go(){scan(document.body);new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(scan)})}).observe(document.body,{childList:true,subtree:true})}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();
