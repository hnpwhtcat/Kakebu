/* ==== v12.47.1 (HAN 01-02 15:29~15:45): 마무리 빈 화면 · 돌격은 "언제, 어디로" · 적 더 단단하고 아프게 · 세트 보상 · 파괴의 길 마나 바 · 큰 적 그리는 순서 ==== */
/* ---- 돌격 게이지(파괴의 길): 그냥 맞히면 한 번 쓸 때 1칸까지 · 예고 중인 적을 끊거나 등을 치면 맞힐 때마다 1칸.
   예고 중인 적을 끊으면(정면 승부처럼) 0.3초 무적. 돌진 자체는 무적 아님. 보스는 끊기지 않고 게이지만 ---- */
/* 등 판정은 돌진을 시작한 자리 기준, 한 번 쓸 때 이미 맞힌 적의 등은 안 침 (꿰뚫고 지나가서 생긴 등은 안 셈) */
function bk47(e){const g=P.lng,x=g&&g.x0!=null?g.x0:P.x;return (x-e.x)*(e.f||1)<-3}
function fg47(n){P.fg46=Math.min(5,(P.fg46||0)+n)}
function lg471(e,w,b){if(!e||!e.d||P.fn46||e.d.duel||e.d.hero)return;const pz=pz47(),U=P.lgU||(P.lgU={p:0});U.s=U.s||new Set();const fst=!U.s.has(e);U.s.add(e);b=b&&fst;
 if(w&&!e.d.boss){P.inv=Math.max(P.inv||0,.3);G.in47=(G.in47||0)+1;for(const q of WARN)if(q.own===e)q.t=99;e.w45=null;if(!e.dead)cl40Hit(e);if(pz)fg47(1)}
 else if(w||(b&&bk47(e))){if(pz)fg47(1)}
 else if(pz&&P.lgU&&!P.lgU.p){P.lgU.p=1;fg47(1)}}
/* ---- 적의 기술 준비(예고 중) 15% 빠르게. 보스는 그대로 ---- */
function wu47(e){return e&&e.d&&!e.d.boss&&!e.d.duel&&!e.d.hero&&e.w45&&!(e.stunT>0)&&!(e.frozen>0)&&G.t-e.w45.t<e.w45.L*.85?1/.85:1}
/* ---- 파괴의 길: 가진 버튼 기술이 모두 마나를 안 쓰면 마나 바 대신 돌격 게이지 ---- */
function mp47Need(){return Object.keys(P.subs||{}).filter(id=>SK[id]&&SK[id].t==='b'&&MPC[id]>0&&mcost(id)>0)}
function mp47Ui(){const t=document.getElementById('mpT');if(!t||!G)return;const vb=t.parentElement;let g=document.getElementById('g47B');
 let on=false;if(pz47()){const nd=mp47Need();G.mp47=nd.join(',');on=!nd.length}
 if(!g){if(!on)return;const st=document.createElement('style');st.textContent='#g47B{display:flex;align-items:center;gap:3px;padding-left:2px}#g47B b{font-size:10px;color:#ffb0a0;margin-right:2px;font-weight:600}#g47B i{width:7px;height:7px;border-radius:50%;background:rgba(0,0,0,.6);box-shadow:0 0 0 1px #c84050}#g47B i.on{background:#ff3850}';document.head.appendChild(st);g=document.createElement('div');g.id='g47B';g.className='vb';g.innerHTML='<b>돌격</b><i></i><i></i><i></i><i></i><i></i>';vb.parentElement.insertBefore(g,vb.nextSibling)}
 if(g._on!==on){g._on=on;g.style.display=on?'flex':'none';vb.style.display=on?'none':''}
 if(on){const n=Math.floor(P.fg46||0);if(g._n!==n){g._n=n;[...g.querySelectorAll('i')].forEach((x,i)=>x.classList.toggle('on',i<n))}}}
/* ---- 큰 적(보스·정예·거대): 그리는 순서 기준을 몸 가운데 깊이로. 주인공이 정말 뒤에 있으면 흐리게 비쳐 보임 ---- */
function big47(o){return !!(o&&o.d&&o.type&&o.h&&(o.d.boss||o.d.elite||o.elite||(o.r||0)>=14))}
let C47=null;
function gh47Draw(list){if(!G||P.dead||G.suck||G.intro||TER)return;const py=P.y+9;let hit=0;
 for(const o of list){if(!big47(o)||o.dead)continue;if(sortY(o)<=py)continue;if(Math.abs(P.x-o.x)<(o.w||o.r*2)*.36+4&&py>o.y-o.h*.5){hit=1;break}}if(!hit)return;
 const src=lc.canvas,W=src.width,H=src.height;if(!C47)C47=document.createElement('canvas');if(C47.width!==W||C47.height!==H){C47.width=W;C47.height=H}
 const c=C47.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);c.setTransform(lc.getTransform());c.imageSmoothingEnabled=false;
 const o0=lc;lc=c;try{drawKnight0()}catch(_){}finally{lc=o0}lc.save();lc.setTransform(1,0,0,1,0,0);lc.globalAlpha=.38;lc.drawImage(C47,0,0);lc.restore();G.gh47=(G.gh47||0)+1}
