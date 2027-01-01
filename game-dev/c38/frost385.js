function frBurst(x,y){const l=(P.subs.frost||0)-1;if(l<0)return;const V=SKV.frost,ice=G.map==='ice',R=frRad(),D=skBase()*V.m[l]*.5,fz=V.fz[l]*1.5*(P.arm==='frost'?1.5:1);
 FRB.push({x,y,t0:G.t,R,ice});snd(ice?'fire_burst':'ice_crack',.32);G.frN=(G.frN||0)+1;
 for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;if(Math.hypot(e.x-x,(e.y-y)*1.25)>R+e.r)continue;
  (SRC='frost',hitE)(e,D*bfac(e),x,y,0);if(e.dead)continue;
  if(ice){burnE(e,D*FRSH/3*1.2,3);const dx=e.x-x,dy=e.y-y,dd=Math.hypot(dx,dy)||1;fling(e,dx/dd*FRPU,dy/dd*FRPU*.8);continue}
  if(e.frLock>G.t)continue;
  if(e.d.boss){e.cslT=G.t+1.5;e.cslS=Math.max(e.cslS||0,.4);e.frSh=1;e.frLock=G.t+4.5}else{const t=fz*(e.d.elite||e.elite?.5:1);e.frozen=Math.max(e.frozen||0,t);e.frzS=G.t;e.frzE=G.t+t;e.frSh=1;e.frLock=G.t+t+3}}}
/* 얼음 깨짐: 서리 폭발에 얼은 적을 다른 공격이 맞히면, 녹으면서 냉기가 둘레(FRSP)의 적을 1초 얼린다. 번진 얼음은 다시 안 번짐 · 녹은 적은 3초 동안 안 얼음 */
const FRNO={frost:1,burn:1,poison:1,bleed:1},FRSP=32,FRPU=150;
function frShatter(e,sx,sy){if(!e||!e.frSh||FRNO[SRC]||G.dmgSrc==='burn')return;const on=e.d.boss?e.cslT>G.t:(e.frozen>0&&e.frzE>G.t);e.frSh=0;if(!on)return;
 if(!e.d.boss){e.frozen=0;e.frzE=G.t}else e.cslT=G.t;e.frLock=G.t+3;G.frSpN=(G.frSpN||0)+1;FX.push({k:'f9',n:'frS',x:e.x,y:e.y-(e.h||16)*.4,s:.6,t:0,life:.35,a:.6});
 for(const o of E){if(o===e||o.dead||o.spawnT>0||o.air||o.bur||o.frLock>G.t||o.frozen>0)continue;if(Math.hypot(o.x-e.x,(o.y-e.y)*1.25)>FRSP+o.r)continue;
  if(o.d.boss){o.cslT=Math.max(o.cslT||0,G.t+1);o.cslS=Math.max(o.cslS||0,.4);o.frLock=G.t+4}else{const t=o.d.elite||o.elite?.5:1;o.frozen=t;o.frzS=G.t;o.frzE=G.t+t;o.frLock=G.t+t+3}
  FX.push({k:'f9',n:'frS',x:o.x,y:o.y-(o.h||16)*.4,s:.45,t:0,life:.3,a:.5})}}
