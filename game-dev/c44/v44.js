/* ==== v12.44 (HAN 01-01 21:00~21:13, 01-02): 묘지 새 단장 · NaN 막기 · 대기 중인 적 · 저주/게이지 ==== */
/* ---- A. 새 그림 (gv44.webp, atlas 26): 망자의 왕 1.15배, 묘지기·살덩이 골렘 그대로, 구울 웅크린 키 약 33 ---- */
const GV44=__GV44__;{const im=new Image();im.onload=()=>{ASSET.gv44=im};im.src='assets/gv44.webp?v=gv1'}
function gv44R(n,r,c){return c.map(i=>GV44[n][r+'_'+i])}
function gv44S(n,L){return L.map(k=>GV44[n][k])}
function gv44Apply(){if(!GV44||gv44Apply.on)return;gv44Apply.on=1;const six=[0,1,2,3,4,5];
 const K={idle:gv44R('fking',0,six),walk:gv44R('fking',1,six),atk:gv44S('fking',['2_1','2_1','2_1','2_1','2_2','2_2','2_3','2_3','2_4','2_5']),
  atkB:gv44S('fking',['3_0','3_1','3_2','3_2','3_2','3_2','3_3','3_4','3_4','3_5']),atk2:gv44S('fking',['4_0','4_1','4_1','4_2','4_2','4_2','4_3','4_4','4_4','4_5']),
  atk3:gv44S('fking',['3_0','3_1','3_2','3_2','3_2','3_2','3_3','3_3','3_4','3_4','3_5','3_5']),sum:gv44S('fking',['4_3','4_4']),hit:gv44S('fking',['5_0','5_0','0_0','0_0']),death:gv44R('fking',5,six)};
 ANIM.fking=Object.assign(ANIM.fking||{},K);ANIM.fkingB=Object.assign(ANIM.fkingB||{},K);
 const gS=gv44S('gkeeper',['3_0','3_1','3_2','3_2','3_2','3_2','3_3','3_3','3_4','3_5']);
 ANIM.gkeeper=Object.assign(ANIM.gkeeper||{},{idle:gv44R('gkeeper',0,six),walk:gv44R('gkeeper',1,six),atk:gv44S('gkeeper',['2_0','2_0','2_1','2_1','2_2','2_2','2_3','2_4','2_4','2_5']),atkB:gS,atk3:gS,
  atk2:gv44S('gkeeper',['3_0','3_0','3_3','3_3','3_4','3_4','2_3','2_4','2_5','2_5']),hit:gv44S('gkeeper',['4_0','4_0','0_0','0_0']),death:gv44R('gkeeper',4,six)});
 ANIM.fgolem=Object.assign(ANIM.fgolem||{},{idle:gv44R('fgolem',0,six),walk:gv44R('fgolem',1,six),atk:gv44S('fgolem',['3_0','3_1','3_1','3_2','3_2','3_2','3_3','3_4','3_4','3_5','3_5']),
  atk2:gv44S('fgolem',['2_0','2_1','2_4','2_5']),hit:gv44S('fgolem',['4_0','4_0','0_0','0_0']),death:gv44R('fgolem',4,six)});
 const gC=gv44S('ghoul',['2_0','2_0','2_1','2_1','2_2','2_2','2_2','2_3','2_4','2_5','2_5']);
 ANIM.ghoul=Object.assign(ANIM.ghoul||{},{idle:gv44R('ghoul',0,six),walk:gv44R('ghoul',1,six),atk:gC,atk2:gC,atk3:gv44R('ghoul',3,six),hit:gv44S('ghoul',['0_0','0_0','0_1','0_1']),death:gv44R('ghoul',4,six)});
 if(ED.fking){ED.fking.r*=1.15;ED.fking.h=Math.round(ED.fking.h*1.15)}if(BWA.fking)for(const k in BWA.fking){const c=BWA.fking[k];c[0]*=1.15;c[1]*=1.15}
 if(ED.ghoul){ED.ghoul.r=8.5;ED.ghoul.h=32}}
/* ---- 구울 덮치기 (따로 나온 구울만, 떼거리·빈틈 채우기 구울은 그대로): 0.5초 웅크림(선 예고) → 90~110 뛰어 덮침 → 착지해 물기 → 0.7초 빈틈 · 쿨 4초 · 동시에 2마리까지 ---- */
function gh44Mark(w){if(!w||w.type!=='ghoul'||w.pn44)return;w.pn44=1;if(!w.tr39){w.tr39=1;w.hp*=1.6;w.max=w.hp;w.dmg*=1.25;w.xpm=(w.xpm||1)*1.6;w.mg=(w.mg||1)*1.6}}
function gh44End(e){const L=e.l44;if(L&&L.w)L.w.t=99;e.l44=null;e.dfr=null;e.l44c=4;if(e.act==='atk3')e.act=null;e.run=0}
function wp44Pose(){const b=G.boss;if(b&&!b.dead&&G.wp43&&ANIM[b.d.anim]&&ANIM[b.d.anim].sum){b.dfr=['sum',Math.floor(G.t*4)%2];b.wp44=1}else if(b&&b.wp44){b.dfr=null;b.wp44=0}}
function gh44(dt){if(!G||G.over||!(dt>0))return;wp44Pose();let n=0;for(const e of E)if(!e.dead&&e.l44)n++;
 for(const e of E){if(!e.pn44)continue;if(e.dead){if(e.l44)gh44End(e);continue}const L=e.l44;
  if(!L){e.l44c=(e.l44c==null?rand(1.5,3):e.l44c)-dt;if(e.l44c>0||n>=2||e.act||e.stunT>0||e.frozen>0||e.tgH>0||e.spawnT>0||e.dragged||e.thr||e.air||e.bur||G.wp43||P.dead)continue;
   const dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy);if(d<55||d>115)continue;const a=Math.atan2(dy,dx),D=Math.min(110,Math.max(90,d));
   e.l44={st:'cr',t:0,a,D};n++;e.f=dx<0?-1:1;e.tgH=Math.max(e.tgH||0,.55);e.dfr=['atk3',0];e.l44.w={k:'l',x:e.x,y:e.y+4,L:D+8,w:9,a,t:0,life:.5,col:'#ff3030',own:e,o39:1};WARN.push(e.l44.w);e.w45={t:G.t,L:.5};continue}
  L.t+=dt;if(e.stunT>0||e.frozen>0||e.dragged||e.thr){gh44End(e);continue}
  if(L.st==='cr'){e.tgH=Math.max(e.tgH||0,.05);e.dfr=['atk3',0];if(L.t>=.5){L.st='air';L.t=0;L.x0=e.x;L.y0=e.y;e.tgH=0;e.act='atk3';e.at=0;e.ad=9;e.hitAt=99;e.hitDone=true;e.run=1}}
  else if(L.st==='air'){if(e.act!=='atk3'){gh44End(e);continue}const k=Math.min(1,L.t/.34);e.x=L.x0+Math.cos(L.a)*L.D*k;e.y=L.y0+Math.sin(L.a)*L.D*k;e.kx=e.ky=0;obstPush(e,e.r);e.dfr=['atk3',1+Math.min(2,Math.floor(k*3))];e.f=Math.cos(L.a)<0?-1:1;
   if(k>=1){L.st='rec';L.t=0;e.act=null;e.run=0;e.tgH=.72;e.dfr=['atk3',4];sfx('slash');if(!P.dead&&Math.hypot(P.x-e.x,P.y-e.y)<e.r+16)hurtP(e.dmg,false,e)}}
  else{e.tgH=Math.max(e.tgH||0,.05);e.dfr=['atk3',L.t<.25?4:5];if(L.t>=.7)gh44End(e)}}}
/* ---- B. NaN: 체력·빚·위치·적 값이 숫자가 아니게 되면 마지막 정상값으로 되돌리고 사냥 기록에 남김 ---- */
function nan44(){if(!G)return;const ok=v=>typeof v==='number'&&isFinite(v),S=P.ng44||(P.ng44={hp:P.maxhp||150,debt:0,x:P.x||0,y:P.y||0});
 for(const k of ['hp','debt','x','y','kx','ky']){const v=P[k];if(v==null&&k!=='hp')continue;if(ok(v))S[k]=v;else{P[k]=k==='kx'||k==='ky'?0:S[k]!=null?S[k]:0;nan44L('주인공 '+k)}}
 for(const e of E){if(e.dead)continue;const T=e.ng44||(e.ng44={});for(const k of ['hp','x','y','dmg']){const v=e[k];if(ok(v))T[k]=v;else{e[k]=T[k]!=null?T[k]:k==='hp'?(e.max>0?e.max:1):k==='dmg'?5:(k==='x'?P.x:P.y);nan44L((e.d&&e.d.name||e.type)+' '+k)}}if(!ok(e.max)||e.max<=0)e.max=Math.max(1,e.hp)}}
function nan44L(w){G.nan44=(G.nan44||0)+1;if(G.nan44<=6)rlEv('NaN 복구: '+w);if(typeof console!=='undefined')console.warn('NaN 복구',w)}
/* ---- C. 왕성: 줄지어 기다리는 적(e.rkW)은 자동 스킬·펫·소환이 노리지 않음 ---- */
function rk44(f){if(!G||!G.cast||!E.some(e=>e.rkW&&!e.dead))return f();const W=E.filter(e=>e.rkW);E=E.filter(e=>!e.rkW);try{return f()}finally{E=E.concat(W)}}
