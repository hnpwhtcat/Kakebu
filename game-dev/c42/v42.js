/* ==== v12.42 (HAN 01-01 20:40~20:42): 콤보 50까지 · 진행도 따라 강해지는 몹 · 보스 기본 공격 세 박자 ==== */
/* ---- B. 진행도 30%까지 그대로, 끝(100%)에 체력·공격 ×1.4 (보스·일기토·용사·소의 방·시험베기장 제외) ---- */
function pr42(e){if(!G||G.test||CK||!e||!e.d||e.d.boss||e.d.duel||e.d.hero||e.illu||e.being)return 1;const pc=csPct(G.mt||0);return 1+.4*Math.max(0,Math.min(1,(pc-30)/70))}
/* ---- C. 보스 기본 공격: 빠름(0.4초, 앞 60° 부채꼴, ×0.8, 가끔 두 번) · 보통(그대로) · 큼(1.2초, 원 1.4배, ×1.5) ·
   섞는 비율 35/35/30, 같은 종류 세 번 연속 없음, 10초 안에 큰 공격 하나는 꼭. 고유 큰 기술(atk3 등)은 30% 길게, 범위 1.2배 ---- */
function bk42Pick(e){if(e.q42d)return 'q';const H=e.b42H||(e.b42H=[]);if(e.b42BT==null)e.b42BT=G.t;let k;
 if(G.t-e.b42BT>9)k='b';else{const r=Math.random();k=r<.35?'q':r<.7?'n':'b'}
 if(H.length>=2&&H[H.length-1]===k&&H[H.length-2]===k){const o=['q','n','b'].filter(x=>x!==k);k=o[Math.random()*2|0]}
 H.push(k);if(H.length>4)H.shift();if(k==='b')e.b42BT=G.t;G.b42N=G.b42N||{q:0,n:0,b:0,h:0};G.b42N[k]++;return k}
function bw42(e,c,dx,dy){const a=Math.atan2(dy,dx),k=e.act==='atk'?bk42Pick(e):'h',W0=Math.max(c[2],e.hitAt);let W=W0,R=c[1];
 if(k==='q')W=.4;else if(k==='b'){W=1.2;R=c[1]*1.4}else if(k==='h'){W=W0*1.3;R=c[1]*1.2;G.b42N=G.b42N||{q:0,n:0,b:0,h:0};G.b42N.h++}
 e.bwf=dx<0?-1:1;e.bwK=k;
 if(k==='q'){const L=(c[0]+c[1])*1.05;e.bw=[e.x,e.y+8,L,a,.52];WARN.push(e.bwW={k:'cone',x:e.x,y:e.y+8,L,a,sp:.52,t:0,life:W,col:'#ff3030',own:e,k42:1})}
 else{e.bw=[e.x+Math.cos(a)*c[0],e.y+8+Math.sin(a)*c[0]*.6,R];WARN.push(e.bwW={k:'c',x:e.bw[0],y:e.bw[1],r:R,t:0,life:W,col:'#ff3030',own:e,k42:1,big42:k==='n'?0:1})}
 e.bwS=1-e.hitAt/W;e.b42M=k==='q'?.8:k==='b'?1.5:1;e.b42T=G.t+W+.25}
function bw42Cone(e){const b=e.bw,dx=P.x-b[0],dy=P.y+8-b[1],d=Math.hypot(dx,dy);if(d>b[2]+4)return false;if(d<8)return true;return Math.abs(angDiff(Math.atan2(dy,dx),b[3]))<=b[4]+.08}
function bw42End(e){if(e.bwK==='q'){if(e.q42d)e.q42d=0;else if(Math.random()<.4)e.q42re=G.t+.2}}
function bw42Re(e){if(e.q42re&&G.t>=e.q42re){e.q42re=0;if(!e.act&&!e.st&&!(e.stunT>0)&&!(e.tgH>0)&&!e.dead){e.q42d=1;e.act='atk';e.at=0;e.hitDone=false;e.bwOn=0}}}
