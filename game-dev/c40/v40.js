/* ==== v12.40 (HAN 01-01 19:06~19:18): 정면 승부 · 등 노리기 · 폭탄 고블린 ==== */
/* ---- B. 등 노리기: 내가 등 뒤로 넘어가면 잠깐 그대로 (일반 .5초, 덩치 .8초, 정예·보스 .4초), 그동안 등 쪽으로 새 공격 못 함 ----
   왔다 갔다 해도 끝없이 안 늘어나게: 한 번 기다린 뒤 1초 동안은 바로 돌아봄. 등 공격 +30% (보스 +15%), 기본·대시·버튼만 */
function bk40Ok(e){const d=e.d;return !(d.duel||d.hero||e.being||e.illu||d.stat||e.cs36||e.rkW||e.seat)}
function bk40D(e){const d=e.d;return (d.boss||d.elite||e.elite)?.4:(d.mv==='heavy'||e.r>=16)?.8:.5}
function bk40Pre(e){e.x40=e.x;e.y40=e.y;e.a40=e.act}
function bk40Back(e){return (P.x-e.x)*(e.f||1)<-3}
function bk40Src(s){return s==='atk'||s==='dash'||(SK[s]&&SK[s].t==='b')}
/* ---- A. 정면 승부: 돌진 중인 적에게 60° 안쪽으로 대시해서 부딪히면 막아냄 ---- */
const CL40=Math.cos(Math.PI/3);
function cl40Chg(e,dt){if(!(e.run||e.act)||e.dragged||e.thr||e.air||e.bur||e.spawnT>0||e.stunT>0||e.frozen>0||e.tgH>0||e.x40==null)return false;if(Math.hypot(e.kx||0,e.ky||0)>60)return false;
 const vx=(e.x-e.x40)/dt,vy=(e.y-e.y40)/dt,v=Math.hypot(vx,vy);if(v<Math.max(150,(e.sp0||e.sp||40)*2.2))return false;const dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy)||1;return (vx*dx+vy*dy)/(v*d)>.6}
function cl40Hit(e){const d=e.d;P.cl40T=G.t;G.clN=(G.clN||0)+1;e.act=null;e.at=0;e.hitDone=true;e.run=0;if(e.type==='pOrc'){e.st=0;e.stt=0;e.cd=rand(3,4)}if(e.cs==='rush'||e.cs==='chg'){e.cs='rec';e.ct=.45}
 const a=Math.atan2(e.y-P.y,e.x-P.x);
 if(d.duel||d.hero){e.hitT=.6;e.stunT=Math.max(e.stunT||0,.6)}
 else if(d.boss){if(bo39(e)&&!op39On(e)&&!(e.op39Cd>G.t)){e.op39T=G.t+1.5;e.op39Cd=G.t+9.5;e.tgH=Math.max(e.tgH||0,1.5);e.hitT=.35;TX.push({x:e.x,y:e.y-e.h-8,v:'빈틈!',t:0,col:'#ffe08a',crit:true});PFQ.push({k:'st',t:0,life:1.5,L:[e]})}else e.tgH=Math.max(e.tgH||0,.3)}
 else if(d.elite||e.elite){e.stunT=Math.max(e.stunT||0,1.2);e.kx=Math.cos(a)*120;e.ky=Math.sin(a)*120}
 else{e.stunT=Math.max(e.stunT||0,2);e.kx=Math.cos(a)*240;e.ky=Math.sin(a)*240}
 FX.push({k:'spr',set:'ahit',x:(e.x+P.x)/2,y:(e.y+P.y)/2-8,w:34,t:0,life:.22});hsAdd(.06);addShake(2,.1);snd('metal_clink',.6,120);TX.push({x:e.x,y:e.y-e.h-14,v:'정면 승부!',t:0,col:'#ffe08a',sm:1});rlEv('정면 승부 → '+(d.name||e.type))}
function ex40(dt){if(!G||G.over||!(dt>0))return;const dash=P.dashT>0&&!P.dead,dvx=P.dashVx||0,dvy=P.dashVy||0,dv=Math.hypot(dvx,dvy)||1,pulled=PULLS.length?new Set(PULLS.map(p=>p.e)):null;
 for(const e of E){if(e.dead||!e.d){continue}
  if(dash&&!(P.cl40T>G.t-.35)&&!(pulled&&pulled.has(e))&&Math.hypot(e.x-P.x,e.y-P.y)<eR(e)+30&&cl40Chg(e,dt)){const ox=P.dsx40==null?P.x:P.dsx40,oy=P.dsy40==null?P.y:P.dsy40,dx=e.x-ox,dy=e.y-oy,dd=Math.hypot(dx,dy)||1;if((dvx*dx+dvy*dy)/(dv*dd)>=CL40){cl40Hit(e);continue}}
  // 돌아보는 틈
  if(!bk40Ok(e)){e.fk40=e.f;continue}if(e.fk40==null){e.fk40=e.f;continue}
  if(e.stunT>0||e.frozen>0){e.f=e.fk40;e.tr40=0;continue}
  if(e.f!==e.fk40){if(!(e.tr40>0)){if(e.trC40>G.t){e.fk40=e.f;continue}const D=bk40D(e);e.tr40=G.t+D;e.trC40=G.t+D+1}
   if(G.t>=e.tr40){e.fk40=e.f;e.tr40=0}else{e.f=e.fk40;if(e.act&&!e.a40&&bk40Back(e)){e.act=null;e.at=0}if(Math.hypot(e.kx||0,e.ky||0)<30&&e.x40!=null){e.x=e.x40+(e.x-e.x40)*.3;e.y=e.y40+(e.y-e.y40)*.3}}}
  else e.tr40=0}}
/* ---- C. 폭탄 고블린 (초원 특징 몹): 떨어져서 불 붙여 던짐 → 떨어진 곳에 원 예고 → 1초 뒤 펑. 터지기 전에 때리면 던진 놈에게 되돌아감 ---- */
const BG40=__BG40__;ANIM.bgob={idle:BG40.idle,walk:BG40.walk,atk:BG40.atk,hit:BG40.hit,death:BG40.death};{const im=new Image();im.onload=()=>{ASSET.bg40=im};im.src='assets/bg40.webp?v=bg1'}
let BB40=[];const BR40=26;
function bg40Fr(L,i,x,y,s,a){const im=ASSET.bg40,f=L[Math.max(0,Math.min(L.length-1,i|0))];if(!im||!f)return;lc.save();lc.globalAlpha=a==null?1:a;const k=s/AHD;lc.drawImage(im,f[0],f[1],f[7],f[8],RP(x-f[4]*k),RP(y-f[5]*k),RP(f[2]*k),RP(f[3]*k));lc.restore()}
function bg40Throw(e){if(BB40.filter(b=>b.st!=='boom').length>=2)return;const tx=P.x+rand(-10,10),ty=P.y+rand(-6,6),b={x:e.x+e.f*6,y:e.y-e.h*.55,x0:e.x+e.f*6,y0:e.y-e.h*.55,tx,ty,t:0,T:.6,st:'fly',own:e,dmg:e.dmg*1.6};BB40.push(b);
 WARN.push({k:'c',x:tx,y:ty,r:BR40,w:0,a:0,t:0,life:b.T+1,own:e,o39:1,bg40:1});b.w=WARN[WARN.length-1];sfx('slash')}
function bg40Ret(b){if(b.st==='ret'||b.st==='boom')return;let t=b.own&&!b.own.dead?b.own:null;if(!t){let bd=1e9;for(const o of E){if(o.dead||o.spawnT>0)continue;const q=Math.hypot(o.x-b.x,o.y-b.y);if(q<bd){bd=q;t=o}}}
 if(b.w)b.w.t=99;b.st='ret';b.t=0;b.x0=b.x;b.y0=b.y;b.tg=t;b.tx=t?t.x:b.x+(b.x-P.x);b.ty=t?t.y:b.y;b.T=.45;TX.push({x:b.x,y:b.y-16,v:'되받아치기!',t:0,col:'#ffe08a',sm:1});sfx('k_spark');G.bgRet=(G.bgRet||0)+1}
function bg40Boom(b){b.st='boom';b.t=0;if(b.w)b.w.t=99;addShake(2.5,.15);snd('fire_burst',.5,120);
 if(b.ret){const dm=Math.max(skBase()*2,b.dmg*2.5);for(const e of E){if(e.dead||e.spawnT>0)continue;if(Math.hypot(e.x-b.x,(e.y-b.y)*1.2)<BR40+e.r){const sv=SRC;SRC='bomb';G.dmgSrc='bomb';hitE(e,dm*bfac(e),b.x,b.y,60,false,false);G.dmgSrc=null;SRC=sv}}}
 else if(Math.hypot(P.x-b.x,(P.y-b.y)*1.2)<BR40+4)hurtP(b.dmg,false,b.own&&!b.own.dead?b.own:null)}
function bg40Upd(dt){if(!BB40.length)return;for(const b of BB40){b.t+=dt;
  if(b.st==='fly'||b.st==='ret'){const q=Math.min(1,b.t/b.T);if(b.st==='ret'&&b.tg&&!b.tg.dead){b.tx=b.tg.x;b.ty=b.tg.y}b.x=b.x0+(b.tx-b.x0)*q;b.y=b.y0+(b.ty-b.y0)*q;b.z=Math.sin(q*Math.PI)*(b.st==='ret'?22:30);
   if(q>=1){if(b.st==='ret'){b.ret=1;bg40Boom(b)}else{b.st='rest';b.t=0;b.z=0}}}
  else if(b.st==='rest'){if(P.dashT>0&&Math.hypot(P.x-b.x,P.y-b.y)<18)bg40Ret(b);else if(b.t>=1)bg40Boom(b)}}
 BB40=BB40.filter(b=>!(b.st==='boom'&&b.t>=.5))}
function bg40Near(x,y,r){for(const b of BB40)if((b.st==='rest'||b.st==='fly')&&Math.hypot(b.x-x,b.y-y)<r)bg40Ret(b)}
function bg40Draw(cx,cy){if(!BB40.length||!ASSET.bg40)return;const L=BG40.bomb,X=BG40.boom;for(const b of BB40){const x=b.x-cx,y=b.y-cy-(b.z||0);
  if(b.st==='boom'){bg40Fr(X,Math.floor(b.t/.5*6),x,y-6,1);continue}
  const i=b.st==='rest'?(b.t>=.7?5:4):Math.floor(G.t*12)%4;bg40Fr(L,i,x,y,1)}}
ed39('pBomb','goblin',{name:'폭탄 고블린',beh:'pBomb',anim:'bgob',shieldG:0,sc:1});
MDESC.pBomb=["초원","떨어져서 폭탄을 던진다 · 떨어진 곳에 붉은 원, 1초 뒤 폭발 · 터지기 전에 때리면 던진 놈에게 되돌아간다","불 붙은 폭탄을 한 아름 지고 다니는 고블린."];
function aiN7(e,D,dt,d,dx,dy,ux,uy,sp,V){if(D.beh!=='pBomb')return null;let vx=V[0],vy=V[1];e.run=false;
 if(e.act==='atk'){e.at+=dt;e.f=dx<0?-1:1;if(!e.hitDone&&e.at>=e.ad*.5){e.hitDone=true;bg40Throw(e)}if(e.at>=e.ad)e.act=null;return[0,0]}
 const keep=125;if(d<keep-20){vx=-ux*sp*1.1;vy=-uy*sp*1.1;e.run=true}else if(d<keep+30){vx=-uy*sp*.45;vy=ux*sp*.45}
 e.cd=(e.cd==null?rand(1.5,2.5):e.cd)-dt;
 if(e.cd<=0&&d<210&&d>50&&BB40.filter(b=>b.st!=='boom').length<2&&big39()<2){e.act='atk';e.at=0;e.ad=.8;e.hitDone=false;e.cd=rand(3.5,4.5);return[0,0]}
 e.f=(e.run?vx:dx)<0?-1:1;return[vx,vy]}
function bg40Arc(a,R){for(const b of BB40){if(b.st!=='rest'&&b.st!=='fly')continue;const dx=b.x-P.x,dy=b.y-P.y,d=Math.hypot(dx,dy);if(d<10||d>R+8)continue;if(Math.cos(Math.atan2(dy,dx)-a)>.5)bg40Ret(b)}}
