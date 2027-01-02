/* ==== v12.45 (HAN 01-02 13:11~13:56): 피해 % 표 · 전투 세트 1단계 · 예고 중 반격 ==== */
/* ---- A. 적 피해: 체력 200 기준 %를 고정 숫자로 (설정 배율은 그대로 곱함, 진행도 따라 끝에 최대 +20%).
   평타·닿기 4% (특징 몹 5%, 정예 5%) · 예고 0.7초 미만 12% · 0.7~1.0초 18% · 1.0초 넘음 23% · 보스 평타 10% · 보스 큰 공격 32% · 전멸 장판 50% ---- */
function tg45(){if(!G||G.test||CK)return 1;const pc=csPct(G.mt||0);return 1+.2*Math.max(0,Math.min(1,(pc-30)/70))}
function dk45(e){const d=e.d,el=d.elite&&!d.boss;return 2*G.diff.dmg*SVe('edmg')/100*(el?SVe('eldmg')/100:1)*(d.boss?SV('bdmg')/100*(G.bossK?1+.25*G.bossK:1):tg45())*(!d.boss&&G.curse?curH():1)}
function dm45Init(e){const d=e&&e.d;if(!G||CK||!d||d.duel||d.hero||e.illu||e.being||e.type==='idrake')return;e.dk45=dk45(e);e.dmg=e.dk45*(d.boss?10:d.elite?5:4)}
let Q45=0;
function dm45Hit(dmg,fly,src){Q45=0;const so=src||P.ebO;if(!so||!so.dk45||!so.d)return dmg;let p=0;const w=so.w45,rec=w&&G.t-w.t<=w.L+(fly?1.3:.6);
 if(so.d.boss){if(so.b42T>G.t&&so.bwK)p=so.bwK==='b'||so.bwK==='h'||so.bwK==='j'?32:10;else if(rec&&w.L>=1)p=32}
 else if(rec)p=w.L<.7?12:w.L<=1?18:23;
 if(!p)return dmg;Q45=1;return p*so.dk45}
function w45Scan(){for(const w of WARN)if(w.own&&!w.s45){w.s45=1;w.own.w45={t:G.t,L:w.life||.6}}}
/* 예고 중인 적을 때리면 +25% (보스는 큰 공격 예고 중에만) */
function wc45(e){if(!e||e.dead||!e.w45)return false;const on=G.t-e.w45.t<e.w45.L;if(!on)return false;return !e.d.boss||e.bwK==='b'||e.bwK==='h'||e.bwK==='j'||e.w45.L>=1}
/* ---- B. 전투 세트: 정예 1 + 부하 3~4 (앞막이·측면·원거리), 평소 1~2세트 · 돌진 세트 / 원거리 세트 ---- */
let S45=[];const RG45=/arch|mage|shoot|cast|priest|spit|sham|gun|bow/;
function s45On(){return !!G&&!G.cast&&!CK&&!G.test&&!G.hd&&!DU&&!HPV&&!(G.boss&&!G.boss.dead)&&!G.intro&&!TER&&(G.mt||0)>=60}
function s45Rng(d){return RG45.test(d.beh||'')||RG45.test(d.id||'')}
function s45Alive(S){return (S.el&&!S.el.dead)||S.fol.some(f=>!f.dead)}
function s45Rw(w){w.k45=1.6;w.xpm=(w.xpm||1)*1.6;w.mg=(w.mg||1)*1.6}
function s45Spawn(){if(S45.g!==G){S45=[];S45.g=G}S45=S45.filter(s45Alive);S45.g=G;if(S45.length>=2||evBlocked())return;if(S45.length===1&&G.t<(G.s45T||0)+6)return;if(nCnt()>11)return;
 const min=Math.min(10,Math.floor((G.mt||0)/60)),L=(mapWaves()[min]||[]).filter(a=>ED[a[0]]&&!ED[a[0]].boss&&!ED[a[0]].elite&&!ED[a[0]].stat);if(!L.length)return;
 const TR=L.filter(a=>!PLAIN39[a[0]]),RG=L.filter(a=>s45Rng(ED[a[0]])),rng=RG.length&&(G.s45N||0)%2===1;G.s45N=(G.s45N||0)+1;G.s45T=G.t;
 const SP=ringPos();let el=null;
 if(rng){el=spawnE(wpickE(RG),SP.x,SP.y);if(el){el.elite=1;el.hp*=1.8;el.max=el.hp;el.dmg*=1.6;el.xpm=(el.xpm||1)*3;if(el.dk45)el.dk45*=SVe('eldmg')/100;if(!G.noTr)try{rollTraits(el)}catch(_){}}}
 else{const t=pickLd&&pickLd();if(t&&ED[t]){G.elX=1;el=spawnE(t,SP.x,SP.y);G.elX=0;if(el&&typeof ldHP==='function')ldHP(el)}}
 if(!el)return;el.og='i';el.s45=1;el.p45=rng?'rng':'chg';el.c45=rand(3,5);s45Rw(el);
 const S={el,fol:[],t:G.t},n=ri(3,4),roles=['front','side','side','ranged'];
 for(let i=0;i<n;i++){const tp=wpickE(TR.length?TR:L),a=Math.random()*6.283,w=spawnE(tp,SP.x+Math.cos(a)*rand(14,26),SP.y+Math.sin(a)*rand(10,20));if(!w)continue;w.og='i';
  const pre=w.hp;tr39(w);w.hp=w.max=(w.tr39&&w.hp>pre?w.hp/1.6:w.hp)*1.8;if(w.type==='ghoul')w.pn44=1;if(!w.tr39){w.tr39=1;w.dmg*=1.25}
  w.r45=s45Rng(w.d)?'ranged':roles[i];w.sg45=i%2?1:-1;w.set45=S;s45Rw(w);S.fol.push(w)}
 S45.push(S)}
function s45Held(e){return e.act||e.stunT>0||e.frozen>0||e.tgH>0||e.dragged||e.thr||e.air||e.bur||e.spawnT>0||e.fleeB||e.l44}
function s45Tick(dt){if(!G||G.over||!(dt>0))return;if(S45.g!==G){S45=[];S45.g=G}w45Scan();if(!S45.length)return;S45=S45.filter(s45Alive);S45.g=G;
 for(const S of S45){const el=S.el&&!S.el.dead?S.el:null,eq=el&&el.q45;
  for(const w of S.fol){if(w.dead)continue;
   if(w.rt45){w.rt45.t+=dt;const R=w.rt45,dx=w.x-P.x,dy=w.y-P.y,d=Math.hypot(dx,dy)||1;w.tgH=Math.max(w.tgH||0,.05);w.mv=true;let vx,vy;
    if(R.t<1.2){vx=dx/d;vy=dy/d}else{vx=-dy/d*R.s;vy=dx/d*R.s;if(d>70){vx-=dx/d*.6;vy-=dy/d*.6}}const sp=(w.sp||40)*1.1;w.x+=vx*sp*dt;w.y+=vy*sp*dt;obstPush(w,w.r);w.f=vx<0?-1:1;if(R.t>=2.4){w.rt45=null;w.tgH=0}continue}
   if(!w.rt45d&&w.hp<w.max*.3&&!w.execd){w.rt45d=1;w.rt45={t:0,s:Math.random()<.5?1:-1};w.act=null;continue}
   if(s45Held(w))continue;const dx=P.x-w.x,dy=P.y-w.y,d=Math.hypot(dx,dy)||1;if(d<26&&w.r45!=='ranged')continue;
   let a0=el?Math.atan2(el.y-P.y,el.x-P.x):Math.atan2(-dy,-dx),R=22;
   if(eq&&eq.st==='w'&&w.r45==='side'){a0=eq.a+Math.PI/2*w.sg45;R=30}else if(w.r45==='side'){a0+=1.15*w.sg45;R=28}else if(w.r45==='ranged')R=95;
   const tx=P.x+Math.cos(a0)*R,ty=P.y+Math.sin(a0)*R,qx=tx-w.x,qy=ty-w.y,q=Math.hypot(qx,qy);if(q<4)continue;const sp=(w.sp||40)*.55*dt;w.x+=qx/q*Math.min(q,sp);w.y+=qy/q*Math.min(q,sp)}
  if(el)s45El(el,dt,S)}}
function s45El(e,dt,S){const q=e.q45,dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy)||1;
 if(q){q.t+=dt;if(e.stunT>0||e.frozen>0||e.dragged||e.thr){s45Stop(e);return}
  if(q.st==='w'){e.tgH=Math.max(e.tgH||0,.05);e.f=Math.cos(q.a)<0?-1:1;if(q.t>=q.W){if(e.p45==='chg'){q.st='go';q.t=0;q.x0=e.x;q.y0=e.y;e.tgH=0;e.act='c45';e.at=0;e.ad=9;e.hitAt=99;e.hitDone=true;e.run=1}else{q.st='rec';q.t=0;for(const o of [-.2,0,.2])eShoot(e,'bfire',q.a+o,150,e.dmg,5,2.4);sfx('shot')}}}
  else if(q.st==='go'){if(e.act!=='c45'){s45Stop(e);return}const k=Math.min(1,q.t/(q.D/300));e.x=q.x0+Math.cos(q.a)*q.D*k;e.y=q.y0+Math.sin(q.a)*q.D*k;e.kx=e.ky=0;obstPush(e,e.r);e.mv=true;
   if(!q.hit&&!P.dead&&Math.hypot(P.x-e.x,P.y-e.y)<e.r+10){q.hit=1;hurtP(e.dmg,false,e)}if(k>=1){q.st='rec';q.t=0;e.act=null;e.run=0;addShake(1.5,.1)}}
  else{e.tgH=Math.max(e.tgH||0,.05);if(q.t>=.8)s45Stop(e)}return}
 if(e.p45==='rng'&&!s45Held(e)&&d<88){const sp=(e.sp||40)*.8*dt;e.x-=dx/d*sp;e.y-=dy/d*sp;obstPush(e,e.r)}
 e.c45-=dt;if(e.c45>0||s45Held(e)||P.dead||G.wp43)return;
 if(e.p45==='chg'){if(d<55||d>170)return;const a=Math.atan2(dy,dx),D=Math.min(170,d+30);e.q45={st:'w',t:0,W:.9,a,D};WARN.push(e.q45.w={k:'l',x:e.x,y:e.y+4,L:D,w:e.r+6,a,t:0,life:.9,col:'#ff3030',own:e,o39:1,big:1});e.w45={t:G.t,L:.9};e.tgH=Math.max(e.tgH||0,.05)}
 else{if(d>200)return;const a=Math.atan2(dy,dx);e.q45={st:'w',t:0,W:.8,a};WARN.push(e.q45.w={k:'l',x:e.x,y:e.y+2,L:Math.min(200,d+20),w:7,a,t:0,life:.8,col:'#ff3030',own:e,o39:1});e.w45={t:G.t,L:.8};e.tgH=Math.max(e.tgH||0,.05)}}
function s45Stop(e){const q=e.q45;if(q&&q.w)q.w.t=99;e.q45=null;if(e.act==='c45')e.act=null;e.run=0;e.c45=e.p45==='chg'?rand(6,8):rand(5,7)}
