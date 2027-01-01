/* v12.38 서리 폭발 (HAN 01-01 15:36 "1번 굿!"): 대시 두 번마다, 대시가 끝난 자리에서 얼음이 터진다 (얼음 지역은 화염 폭발).
   얼린 적을 다음에 때리면 얼음이 깨지며 추가 피해 (터짐의 60%). 그림: art/mobs_ice/ice_fx.png 4번째 줄 (art38/ib38.py), 화염은 fxSW */
const IB38=__IB38__,IBI=new Image();IBI.src='assets/ib38.webp?v=ib1';let FRB=[];
const FRR=66,FRSH=.6;
function frRad(){return FRR*Math.min(1.3,P.area||1)}
function frBurst(x,y){const l=(P.subs.frost||0)-1;if(l<0)return;const V=SKV.frost,ice=G.map==='ice',R=frRad(),D=skBase()*V.m[l],fz=V.fz[l]*(P.arm==='frost'?1.5:1);
 FRB.push({x,y,t0:G.t,R,ice});snd(ice?'fire_burst':'ice_crack',.32);addShake(2,.12);G.frN=(G.frN||0)+1;
 for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;if(Math.hypot(e.x-x,(e.y-y)*1.25)>R+e.r)continue;
  (SRC='frost',hitE)(e,D*bfac(e),x,y,30);if(e.dead)continue;
  if(ice){burnE(e,D*FRSH/3,3);continue}
  e.frSh=D*FRSH;if(e.d.boss){e.cslT=G.t+1.5;e.cslS=Math.max(e.cslS||0,.4)}else{const t=fz*(e.d.elite||e.elite?.5:1);e.frozen=Math.max(e.frozen||0,t);e.frzS=G.t;e.frzE=G.t+t}}}
/* 얼음 깨기: 서리 폭발에 얼은 적을 다른 공격이 맞히면 한 번 */
const FRNO={frost:1,frshat:1,burn:1,poison:1,bleed:1};
function frShatter(e,sx,sy){if(!e||!e.frSh||e.dead||FRNO[SRC]||G.dmgSrc==='burn')return;const on=e.d.boss?e.cslT>G.t:(e.frozen>0&&e.frzE>G.t);const d=e.frSh;e.frSh=0;if(!on)return;
 if(!e.d.boss){e.frozen=0;e.frzE=G.t}else e.cslT=G.t;FX.push({k:'f9',n:'frS',x:e.x,y:e.y-(e.h||16)*.4,s:.7,t:0,life:.35,a:.95});(SRC='frshat',hitE)(e,d*bfac(e),sx,sy,20)}
function frbDraw(){if(!FRB.length)return;FRB=FRB.filter(b=>G.t-b.t0<.55);for(const b of FRB){const k=(G.t-b.t0)/.55,al=k>.75?(1-k)*4:1;
 if(b.ice){const L=KLF.fxSW;if(L){const j=Math.min(L.length-1,Math.floor(k*L.length));klD('fxSW',j,LX(b.x),LY(b.y),b.R*2/(L[0][3]/2),al)}continue}
 if(!IBI.complete||!IBI.naturalWidth)continue;const F=IB38.f,q=F[Math.min(F.length-1,Math.floor(k*F.length))],s=b.R*2/IB38.W;
 lc.save();lc.globalAlpha*=al;lc.drawImage(IBI,q[0],q[1],q[2],q[3],LX(b.x)+q[4]*s,LY(b.y)+q[5]*s,q[2]*s,q[3]*s);lc.restore()}}
