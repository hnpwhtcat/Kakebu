/* ==== v12.49 (HAN 01-02 17:51~18:05): 세 갈래 길 · 죽음의 기운 · 읽어야 이기는 보스 · 크기 ====
   파괴: 플레임 슬래시 불바다(땅) / 불꽃 검(칼) · 저주: 안 고른 아가리·수확이 저주 폭발 때 2%로 저절로 ·
   지배: 멈춘 채 죽은 적이 내 병사로 · 죽음의 기운: 맞으면 두 배, 안 때리면 3초 뒤부터 빠짐 ·
   보스: 새 모양 5가지(도넛·반쪽·십자→X·줄무늬·따라오는 원)를 2~3개 이어서, 엇박, 절반부터 분노, 보스마다 특기 ·
   크기: 사람 모습 보스는 주인공(44)의 1.6배, 사람형 몹·정예는 같거나 조금 크게, 골렘·괴물은 크게 */
let FG49=2.5;const V49={solMax:4,solT:20,solK:.88,idle:2,idleDelay:3,idleMin:10};
let SOL49=[],HZ49=[],BPC49=null;
/* ---- 크기 (frame 높이 기준, 주인공 44) ---- */
const SZ49={gkeeper:.721,fking:.704,bargul:.681,fhero:.704,lich:.722,
 farmer:1.2,bandit:1.33,desert:1.15,robber:1.2,bshield:1.18,orc:1.17,archer:1.33,gknight:1.26,fsoldier:1.08,orcar:1.2,fassn:1.18,pOrc:1.17,pVol:1.2,rzeal:1.08,rdark:1.08,
 orcChamp:1.12,necro:1.28,warden:1.15,stalker:1.21,rqueen:1.11,hBell:1.35,hHorn:1.35,bIvren:1.21,bNeris:1.21,bRazak:1.13,leon:1.21,elis:1.13,balt:1.12,kail:1.22,exo:1.16,goatp:.78,mking:.9,
 sKnight:.95,gguard:.95,iknight:.92,tyrant:.95,
 golem:1.45,iceGolem:1.45,lavaGolem:1.45,fgolem:1.24,ragG:1.22,spiderQueen:1.34,swolf:1.16};
(function(){for(const k in SZ49){const d=ED[k];if(!d)continue;const m=SZ49[k];d.sc=(d.sc||1)*m;if(d.r)d.r*=m;const A=typeof BWA!=='undefined'&&BWA[k];if(A&&m<1)for(const q in A){const c=A[q];c[0]*=m;c[1]*=m}}})();
function sz49Txt(){const L=[];for(const k in SZ49){const d=ED[k],A=d&&ANIM[d.anim];if(!A||!A.idle)continue;const h=A.idle[0][3]/AHD*(d.sc||1)*(d.boss?1.25:1);L.push(d.name+' '+Math.round(h))}return L.join(', ')}

/* ---- 공통: 적이 멈춰 있나 ---- */
function st49(e){return e.frozen>0||e.stunT>0||e.grW>G.t||e.pinV>G.t||!!e.dragged}
function s49c(){return !!(P&&G&&P.main==='c'&&!G.test)}
function sc49(){return !!(G&&(G.csCin||G.csCam||(typeof CK!=='undefined'&&CK)||WP||G.intro||G.suck))}

/* ==== 파괴: 플레임 슬래시 두 갈래 ==== */
function fl49Fin(e){if(P.flW!=='B'||!e||!(e.brT>0)||e.dead)return 1;e.brT=0;G.fl49F=(G.fl49F||0)+1;flBoom(e.x,e.y,1);TX.push({x:e.x,y:e.y-e.h-10,v:'불꽃 폭발!',t:0,col:'#ffb070',crit:true});return 1.5}
function fl49Strike(p,w){if(w!==0)return;const F=p.F;let b=null,bv=-1;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||e.d.stat)continue;const dx=e.x-p.x,dy=e.y-p.y,d=Math.hypot(dx,dy);if(d>96+e.r)continue;if(d>e.r+10&&Math.abs(angDiff(Math.atan2(dy,dx),p.a))>1.2)continue;const v=(e.d.boss?3:(e.d.elite||e.elite)?2:1)*1000-d;if(v>bv){bv=v;b=e}}
 const x=b?b.x:p.x+Math.cos(p.a)*40,y=b?b.y+(b.h||16)*.35:p.y+12+Math.sin(p.a)*32;xfx('fcrk',x,y,.7,1.1,1,0,{under:1});xfx('fbig',x,y+1,.62,1.3*Math.sqrt(P.area),1,0,{z:1});
 addShake(7,.32);hsAdd(.07);sfx('boom');sfx('evo');G.fl49S=(G.fl49S||0)+1;if(!b)return;
 (SRC='flame',hitE)(b,F.dmg*2.1*rand(.95,1.05),p.x,p.y,20);burnE(b,F.b,3);if(!b.dead&&!b.d.boss){const el=b.d.elite||b.elite;b.act=el?b.act:null;b.stunT=Math.max(b.stunT||0,el?.5:.9)}}
function fl49Trail(){const L=P.lng;if(!L||P.flW!=='A'||!(P.subs.flame>0)){P.fl49X=null;return}if(P.fl49X!=null&&Math.hypot(P.x-P.fl49X,P.y-P.fl49Y)<13)return;P.fl49X=P.x;P.fl49Y=P.y;if(FIREG.length>140||pudAt(P.x,P.y+6))return;const V=SKV.flame,l=P.subs.flame-1;FIREG.push({x:P.x,y:P.y+6,t:0,life:3.5,tick:0,dps:skBase()*V.b[l]*1.5*FG49,id:1e9});G.fl49T=(G.fl49T||0)+1}

/* ==== 저주: 안 고른 쪽이 저주 폭발 자리에서 저절로 ==== */
function cx49(X,Y){if(!P||!P.subs||G.test)return;const own=P.subs.maw>0?'maw':P.subs.scythe>0?'scythe':null;if(!own||G.t<(P.cx49T||0)||Math.random()>=.02)return;P.cx49T=G.t+10;const l=Math.max(0,Math.min(4,P.subs[own]-1));G.cx49N=(G.cx49N||0)+1;
 if(own==='maw'){const V=SKV.scythe,R=42*P.area,B=skBase();let n=0;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||e.d.stat)continue;if(Math.hypot(e.x-X,(e.y-Y)*1.2)>R+e.r)continue;(SRC='cx49',hitE)(e,B*V.a[l]*bfac(e),X,Y,40);if(!e.dead)crsAdd(e,1);if(n++<3)FX.push({k:'hvb',f:'b'+(n%2),x:e.x,y:e.y-(e.h||16)*.4,t:0,life:.25,r:rand(-60,60)})}
  FX.push({k:'spr',set:'slam',x:X,y:Y+4,w:R*1.6,t:0,life:.4,bot:1});TX.push({x:X,y:Y-24,v:'수확',t:0,col:'#d8a8ff',sm:1});snd('k_spark',.5)}
 else{const V=SKV.maw,tg=nearest(X,Y,90),a0=tg?Math.atan2(tg.y-Y,tg.x-X):Math.random()*6.283,R=Math.min(64,V.r[l]*P.area),d=skBase()*V.m[l]*.5,s=Math.min(1.35,P.area*(.68+.04*l));
  for(let i=0;i<2;i++)MWS.push({k:'a',v:1.75,t:0,a:a0+(i?.18:-.18),R,d,l,s,cu:1,end:i===1,x:X,y:Y-6,fx49:1,sx:X,sy:Y-6});TX.push({x:X,y:Y-24,v:'원혼의 아가리',t:0,col:'#d8a8ff',sm:1});snd('maw_bite',.3)}}

/* ==== 지배: 멈춘 채 죽은 적이 내 병사로 ==== */
function sl49Role(e){const t=e.type,b=e.d.beh||'';if(/shield|cguard/i.test(t)||b==='rshield')return 's';if(['archer','orcar','pVol','mArcher','mXbow','rmar','kail'].includes(t)||b==='archer'||b==='iarch'||b==='pVol'||b==='rminion')return 'a';return 'm'}
function k49(e){if(!s49c()||!e||!e.d||e.illu||e._kl||e.d.boss||e.d.duel||e.d.hero||e.d.stat||e.fort||e.cs36||e.being||e.phy||e.csDraw||e.csArt||e.d.rkArt)return;if(e.noxp&&!(e.d.elite||e.elite))return;if(!st49(e)||sc49())return;const A=ANIM[e.d.anim];if(!A||!A.idle)return;
 const el=!!(e.d.elite||e.elite);if(el){for(const s of SOL49)if(s.el)s.end=1}else{const rg=SOL49.filter(s=>!s.el&&!s.end);if(rg.length>=V49.solMax)rg.sort((a,b)=>a.life-b.life)[0].end=1}
 const s={sol49:1,type:e.type,d:Object.assign({},e.d,{elite:0,bounty:0,herald:0}),x:e.x,y:e.y,w:e.w,h:e.h,r:e.r||8,f:e.f||1,xs:e.xs,ph:0,t:0,mv:false,act:null,at:0,ad:.4,st:0,hp:1,max:1,el,life:el?1e9:V49.solT,cd:.6,tintC:'#4aa8ff',spawnT:.5,dead:false,down:0,flash:0,kx:0,ky:0,role:sl49Role(e),bs:0};
 SOL49.push(s);G.sl49N=(G.sl49N||0)+1;if(el)G.sl49E=(G.sl49E||0)+1;TX.push({x:e.x,y:e.y-e.h-6,v:el?'정예를 데려왔다!':'내 병사',t:0,col:'#8ac8ff',crit:el,sm:!el});snd('summon',.35)}
function sl49Clear(){for(const s of SOL49)if(!s.dead&&onScreen(s.x,s.y,10))part(s.x,s.y-6,'#8ac8ff',5,25,.4);SOL49=[]}
function sl49Act(s){const A=ANIM[s.d.anim];if(A&&A.atk){s.act='atk';s.at=0;s.ad=.4}}
function sl49Roar(){if(!s49c()||!SOL49.length)return;let b=null,bv=-1;for(const e of E){if(e.dead||e.spawnT>0||e.d.stat||e.illu)continue;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d>150)continue;const v=(e.d.boss?3:(e.d.elite||e.elite)?2:1)*1000-d;if(v>bv){bv=v;b=e}}if(!b)return;for(const s of SOL49){s.tg=b;s.tgT=G.t+3}G.sl49R=(G.sl49R||0)+1;TX.push({x:b.x,y:b.y-b.h-8,v:'돌격!',t:0,col:'#8ac8ff',crit:true})}
function sl49Tick(dt){if(!SOL49.length)return;if(!s49c()||sc49()||P.dead||G.over){sl49Clear();return}
 const bt=G.boss&&!G.boss.dead?G.boss:null;if(bt&&G.sl49B!==bt){G.sl49B=bt;sl49Clear();return}
 const B=skBase(),bs=P.subs.bspike>0;
 for(const s of SOL49){s.t+=dt;s.life-=dt;if(s.flash>0)s.flash-=dt;if(s.end||s.life<=0){s.dead=true;part(s.x,s.y-6,'#8ac8ff',5,25,.4);continue}if(s.spawnT>0){s.spawnT=Math.max(0,s.spawnT-dt);continue}
  if(s.act){s.at+=dt;if(s.at>=s.ad)s.act=null}s.cd-=dt;
  if(s.tg&&(s.tg.dead||!(s.tgT>G.t)))s.tg=null;const tg=s.tg||nearest(s.x,s.y,s.role==='a'?150:110);let tx,ty;
  if(s.role==='s'&&!s.tg){const n=nearest(P.x,P.y,140);if(n){const a=Math.atan2(n.y-P.y,n.x-P.x);tx=P.x+Math.cos(a)*26;ty=P.y+Math.sin(a)*20}else{tx=P.x+P.f*16;ty=P.y+4}}
  else if(s.role==='a'){if(tg){const a=Math.atan2(tg.y-P.y,tg.x-P.x);tx=P.x-Math.cos(a)*24;ty=P.y-Math.sin(a)*18}else{tx=P.x-P.f*18;ty=P.y-6}}
  else if(tg){tx=tg.x-(tg.x<s.x?-1:1)*((tg.r||8)+s.r*.6);ty=tg.y}else{const k=SOL49.indexOf(s);tx=P.x+Math.cos(k*1.7+s.t*.4)*28;ty=P.y+Math.sin(k*1.7+s.t*.4)*18}
  const dx=tx-s.x,dy=ty-s.y,d=Math.hypot(dx,dy)||1,sp=(s.tg?125:82)*(s.el?.9:1);s.mv=d>4&&!s.act;if(s.mv){const m=Math.min(d,sp*dt);s.x+=dx/d*m;s.y+=dy/d*m;obstPush(s,6)}
  if(tg)s.f=tg.x<s.x?-1:1;else if(Math.abs(dx)>1)s.f=dx<0?-1:1;
  if(tg&&s.cd<=0){const dd=Math.hypot(tg.x-s.x,tg.y-s.y),k=(s.el?2.6:1)*(s.tg?2:1);
   if(s.role==='a'&&dd<150){s.cd=1.2;sl49Act(s);const a=Math.atan2(tg.y-6-(s.y-12),tg.x-s.x);PB.push({k:'mbolt',src:'sol49',x:s.x+s.f*6,y:s.y-12,vx:Math.cos(a)*200,vy:Math.sin(a)*200,r:4,dmg:B*.45*k*bfac(tg),life:.9,pierce:1,hit:new Set(),ex:0,t:0})}
   else if(s.role!=='a'&&dd<(tg.r||8)+s.r*.6+12){s.cd=s.role==='s'?1:.8;sl49Act(s);G.sumHit=1;const hk=(SRC='sol49',hitE)(tg,B*(s.role==='s'?.3:.5)*k*bfac(tg),s.x,s.y,s.role==='s'?90:40);G.sumHit=0;if(hk){impact(tg.x,tg.y-tg.h*.3,false);db48Add(.15,'병사')}}}
  if(bs){s.bs-=dt;if(s.bs<=0){s.bs=1.5;let n=0;for(const e of E){if(e.dead||e.spawnT>0||e.d.stat||n>=3)continue;if(Math.hypot(e.x-s.x,e.y-s.y)>20+e.r)continue;n++;(SRC='bspike',hitE)(e,B*.25*bfac(e),s.x,s.y,20);e.slow=Math.max(e.slow||0,1.2)}if(n)FX.push({k:'spr',set:'simp',x:s.x,y:s.y+4,w:26,t:0,life:.4,bot:1})}}}
 SOL49=SOL49.filter(s=>!s.dead)}

/* ==== 죽음의 기운: 안 때리면 빠짐 ==== */
function id49(dt){if(!db48On()||!P||P.dead||P.sk48)return;const p=P.db48==null?100:P.db48;if(!isFinite(p)){P.db48=100;return}if(p<=V49.idleMin)return;if(G.paused||G.over||sc49()){G.h49=Math.max(G.h49||0,G.t-V49.idleDelay+.5);return}
 let near=false;for(const e of E){if(e.dead||e.spawnT>0||e.d.stat||e.illu||e.hide)continue;if(Math.abs(e.x-P.x)<VW*.55&&Math.abs(e.y-P.y)<VH*.55){near=true;break}}
 if(!near){G.h49=Math.max(G.h49||0,G.t-V49.idleDelay+1);return}if(G.t-(G.h49||0)<V49.idleDelay)return;const v=Math.min(p-V49.idleMin,V49.idle*dt);P.db48=p-v;G.id49L=(G.id49L||0)+v}

/* ==== 보스: 읽어야 이기는 연속기 ==== */
const BP49={baal:{s:['circ','donut'],sp:'fwall'},fhero:{s:['half','cross'],sp:'counter'},lich:{s:['stripe','follow'],sp:'spiral'},bargul:{s:['cross','follow','half'],sp:'leap'},gkeeper:{s:['donut','stripe'],sp:'hands'},fking:{s:['half','donut','circ'],sp:'raise'},kking:{s:['circ','half','stripe']}},
 BPN49={circ:'원',donut:'도넛',half:'반쪽',cross:'십자',xcross:'X자',stripe:'줄무늬',stripe2:'줄무늬(뒤바뀜)',follow:'따라오는 원',hands:'무덤 손',leap:'도약',lcross:'청염 십자',fwall:'불의 벽',counter:'반격 자세',spiral:'얼음 나선',raise:'병사 일으키기',hz:'남은 바닥'},
 BPP49={circ:22,donut:22,half:22,cross:20,xcross:20,stripe:18,stripe2:18,follow:12,hands:12,leap:22,lcross:18,fwall:20,counter:24,hz:6},
 BPW49={circ:1,donut:1.25,half:1,cross:.95,xcross:.75,stripe:1,stripe2:.8,leap:.9,lcross:.7,fwall:2,counter:1.6,spiral:2.4,raise:.9};
function wt49(){return (typeof S47==='function'?S47('wtm'):100)/100}
function bw49(C,o){o.t=0;o.col='#ff3031';o.bp49=1;WARN.push(o);if(C)C.ws.push(o);return o}
function inC49(x,y,r){const dx=(P.x-x)/(r*1.15+2),dy=(P.y+8-y)/(r*1.15*.6+2);return dx*dx+dy*dy<=1}
function inL49(x,y,a,L,hw){const dx=P.x-x,dy=P.y+8-y,al=dx*Math.cos(a)+dy*Math.sin(a),pp=Math.abs(-dx*Math.sin(a)+dy*Math.cos(a));return al>=-4&&al<=L+4&&pp<=hw+3}
function bp49Ok(e){return !!(e&&!e.dead&&e.d&&e.d.boss&&BP49[e.type]&&!e.illu&&!e.seat&&!e.d.duel&&!e.d.hero&&!(e.spawnT>0)&&!G.test&&!(typeof BGK!=='undefined'&&BGK&&BGK.b===e)&&!(typeof TER!=='undefined'&&TER))}
function bp49Hit(e,k){if(!P||P.dead||!e||G.over)return;const p=BPP49[k]||20,k0=e.bwK,t0=e.b42T,m0=e.b42M,hp0=P.hp;e.bwK='p49';e.p49p=p;e.b42T=G.t+.05;e.b42M=1;try{hurtP(e.dmg,false,e)}finally{e.bwK=k0;e.b42T=t0;e.b42M=m0}if(P.hp<hp0){const H=G.bp49H||(G.bp49H={});H[k]=(H[k]||0)+1}}
function bp49Cancel(){const C=BPC49;if(!C)return;for(const w of C.ws)w.t=99;const e=C.e;if(e){e.lift=0;e.grdT=0;e.bp49On=0;e.bp49N=G.t+6}BPC49=null}
function bp49Plan(e){const D=BP49[e.type],ang=e.hp<e.max*.5,n=(Math.random()<.5?2:3)+(ang?1:0),q=[];let last=null;const sp=D.sp&&!(e.bp49Sp)&&Math.random()<.4;const si=sp?Math.floor(Math.random()*n):-1;
 for(let i=0;i<n;i++){if(i===si){q.push(D.sp);if(D.sp==='leap')q.push('lcross');last=D.sp;continue}const o=D.s.filter(k=>k!==last);let k=o[Math.floor(Math.random()*o.length)];if(k==='donut'&&Math.hypot(P.x-e.x,P.y-e.y)>95)k=D.s.find(x=>x!=='donut'&&x!==last)||'circ';q.push(k);if(k==='cross')q.push('xcross');else if(k==='stripe')q.push('stripe2');last=k}
 e.bp49Sp=sp?1:0;return q}
function bp49Start(e){BPC49={e,q:bp49Plan(e),i:-1,s:null,ws:[],ph2:!!e.ph2,t:0};e.bp49On=1;G.bp49C=(G.bp49C||0)+1}
function bp49Step(C){const e=C.e,k=C.q[++C.i],W=(BPW49[k]||1)*wt49(),s={k,t:0,W,hold:0,done:0,spots:[]};C.s=s;G.bp49S=G.bp49S||{};G.bp49S[k]=(G.bp49S[k]||0)+1;
 if(C.i>0&&['circ','half','cross','xcross','stripe','stripe2','donut'].includes(k)&&Math.random()<.25)s.hold=.4*wt49();
 const ex=e.x,ey=e.y+8;e.f=P.x<e.x?-1:1;
 if(k==='circ'){s.c={x:P.x,y:P.y+8,r:56};bw49(C,{k:'c',x:s.c.x,y:s.c.y,r:56,life:W});s.spots=[[s.c.x,s.c.y]]}
 else if(k==='donut'){s.c={x:e.x,y:e.y+e.h*.42-2,r:Math.max(34,(e.r||16)+24)};s.spots=[[e.x+rand(-90,90),e.y+rand(30,60)]];snd('bossC',.4,200);TX.push({x:P.x,y:P.y-40,v:'발밑으로!',t:0,col:'#ffe08a',crit:true})}
 else if(k==='half'){const a=Math.atan2(P.y-e.y,P.x-e.x);s.a=a;s.o={x:ex,y:ey};for(const d of[-.78,.78])bw49(C,{k:'cone',x:ex,y:ey,a:a+d,L:150,sp:.82,life:W});s.spots=[[ex+Math.cos(a)*70,ey+Math.sin(a)*50]]}
 else if(k==='cross'||k==='xcross'||k==='lcross'){const o=k==='lcross'?{x:e.x,y:e.y+8}:{x:ex,y:ey};s.o=o;const off=k==='xcross'?Math.PI/4:0;s.as=[0,1,2,3].map(i=>i*Math.PI/2+off);for(const a of s.as)bw49(C,{k:'l',x:o.x,y:o.y,a,L:190/1.15,w:14/1.15,life:W});const a=s.as[Math.floor(Math.random()*4)];s.spots=[[o.x+Math.cos(a)*80,o.y+Math.sin(a)*80]]}
 else if(k==='stripe'||k==='stripe2'){if(k==='stripe'||!C.sp0)C.sp0={x:P.x,y:P.y+8};const p=C.sp0;const off=k==='stripe2'?24:0;s.ys=[];for(let i=-3;i<=3;i++){const y=p.y+i*48+off;s.ys.push(y);bw49(C,{k:'l',x:p.x-170,y,a:0,L:340/1.15,w:12/1.15,life:W})}s.x0=p.x-170;s.spots=[[p.x+rand(-80,80),s.ys[Math.floor(Math.random()*7)]]]}
 else if(k==='follow'||k==='hands'){const n=k==='hands'?5:3,gap=(k==='hands'?.35:.45)*wt49(),w2=(k==='hands'?.7:.8)*wt49(),r=k==='hands'?22:26;s.subs=[];for(let i=0;i<n;i++)s.subs.push({at:i*gap,w:w2,r});s.W=(n-1)*gap+w2}
 else if(k==='leap'){s.c={x:P.x,y:P.y+8,r:40};s.from={x:e.x,y:e.y};bw49(C,{k:'c',x:s.c.x,y:s.c.y,r:40,life:W});s.spots=[[s.c.x,s.c.y]];snd('dash',.5)}
 else if(k==='fwall'){s.c={x:P.x,y:P.y+8};s.g=Math.random()*6.283;s.R0=110;s.n=14;s.ring=[];for(let i=0;i<s.n;i++){const a=i/s.n*6.283;if(Math.abs(angDiff(a,s.g))<.4)continue;s.ring.push({a,w:bw49(C,{k:'c',x:s.c.x,y:s.c.y,r:15,life:9})})}TX.push({x:P.x,y:P.y-40,v:'틈으로!',t:0,col:'#ffb070',crit:true});sfx('boss')}
 else if(k==='counter'){s.hp0=e.hp;e.grdT=G.t+W;TX.push({x:e.x,y:e.y-e.h-8,v:'반격 자세',t:0,col:'#bfe8ff',crit:true});snd('metal_clink',.5)}
 else if(k==='spiral'){s.a0=Math.random()*6.283;s.n=0;bw49(C,{k:'c',x:e.x,y:e.y+e.h*.3,r:42,life:.6*wt49()});s.lead=.6*wt49()}
 else if(k==='raise'){s.pts=[];const n=5,a0=Math.random()*6.283;for(let i=0;i<n;i++){const a=a0+i/n*6.283,x=P.x+Math.cos(a)*62,y=P.y+Math.sin(a)*44;s.pts.push([x,y]);bw49(C,{k:'c',x,y:y+8,r:14,life:W})}}}
function bp49Impact(C,s){const e=C.e,k=s.k;let hit=false;for(const w of C.ws)if(w.t<w.life)w.t=w.life;
 if(k==='circ'||k==='leap')hit=inC49(s.c.x,s.c.y,s.c.r);
 else if(k==='donut'){const c=s.c,dx=(P.x-c.x)/c.r,dy=(P.y+9-c.y)/(c.r*WAR43);hit=Math.hypot(P.x-c.x,P.y-c.y)<240&&dx*dx+dy*dy>1;addShake(4,.3);sfx('boom')}
 else if(k==='half'){const dx=P.x-s.o.x,dy=P.y+8-s.o.y;hit=Math.hypot(dx,dy)<160&&Math.abs(angDiff(Math.atan2(dy,dx),s.a))<1.62}
 else if(k==='cross'||k==='xcross'||k==='lcross')hit=s.as.some(a=>inL49(s.o.x,s.o.y,a,190,14));
 else if(k==='stripe'||k==='stripe2')hit=P.x>=s.x0-3&&P.x<=s.x0+343&&s.ys.some(y=>Math.abs(P.y+8-y)<=14);
 else if(k==='raise'){for(const [x,y] of s.pts){if(E.length>=200)break;const t=G.map==='ice'?'fsoldier':'gknight',m=spawnE(t,x,y);if(!m)continue;m.spawnT=.6;m.noxp=1;m.undead=1;FX.push({k:'spr',set:'hrift',x:m.x,y:m.y+m.h*.45,w:28,t:0,life:.6,bot:1,under:1})}sfx('summon')}
 if(k==='leap'){e.x=s.c.x;e.y=s.c.y-8;e.lift=0;obstPush(e,e.r||10);addShake(6,.35);sfx('boom')}
 if(['circ','half','cross','xcross','lcross','stripe','stripe2'].includes(k)){addShake(2.5,.18);sfx('boom')}
 if(hit)bp49Hit(e,k);if(e.hp<e.max*.5&&s.spots.length)for(const [x,y] of s.spots)hz49(x,y,e)}
function hz49(x,y,e){if(HZ49.length>=6)return;HZ49.push({x,y,r:18,T:4.5,t:0,tick:.3,e,w:bw49(null,{k:'c',x,y,r:18,life:9})})}
function hz49Tick(dt){if(!HZ49.length)return;for(const h of HZ49){h.t+=dt;h.w.t=h.w.life*.5;h.tick-=dt;if(h.t>=h.T||!h.e||h.e.dead){h.done=1;h.w.t=99;continue}if(h.tick<=0&&inC49(h.x,h.y,h.r)){h.tick=.6;bp49Hit(h.e,'hz')}}HZ49=HZ49.filter(h=>!h.done)}
function bp49Tick(dt){hz49Tick(dt);const C=BPC49,b=G.boss;
 if(C){const e=C.e;if(!bp49Ok(e)||e!==G.boss||WP||sc49()||P.dead||G.over||!!e.ph2!==C.ph2){bp49Cancel();return}
  e.tgH=Math.max(e.tgH||0,.15);e.act=null;e.mv=false;C.t+=dt;
  if(!C.s){if(C.i+1>=C.q.length){if(C.end==null)C.end=C.t;if(C.t-C.end>=.2){BPC49=null;e.bp49On=0;e.lift=0;e.op39T=G.t+2.2;e.op39Cd=G.t+3;e.tgH=Math.max(e.tgH||0,2.2);e.act=null;e.hitT=.35;G.bp49O=(G.bp49O||0)+1;G.opN=(G.opN||0)+1;TX.push({x:e.x,y:e.y-e.h-8,v:'빈틈!',t:0,col:'#ffe08a',crit:true});PFQ.push({k:'st',t:0,life:2.2,L:[e]});sfx('k_spark');e.bp49N=G.t+2.2+rand(8,11)}return}if(C.gap>0){C.gap-=dt;return}bp49Step(C)}
  const s=C.s;s.t+=dt;
  if(s.hold&&s.t>=s.W-.1&&s.t<s.W+s.hold)for(const w of C.ws)if(w.t<w.life)w.t=Math.min(w.t,w.life-.07);
  if(s.k==='follow'||s.k==='hands'){for(const u of s.subs){if(!u.c&&s.t>=u.at){u.c={x:P.x,y:P.y+8};bw49(C,{k:'c',x:u.c.x,y:u.c.y,r:u.r,life:u.w})}if(u.c&&!u.hit&&s.t>=u.at+u.w){u.hit=1;addShake(1.6,.1);sfx('k_bone');if(inC49(u.c.x,u.c.y,u.r))bp49Hit(e,s.k);if(e.hp<e.max*.5&&Math.random()<.34)hz49(u.c.x,u.c.y,e)}}if(s.subs.every(u=>u.hit)){C.s=null;C.gap=.25}return}
  if(s.k==='leap'){const q=Math.max(0,Math.min(1,(s.t-.3)/Math.max(.2,s.W-.3)));e.x=s.from.x+(s.c.x-s.from.x)*q;e.y=s.from.y+(s.c.y-8-s.from.y)*q;e.lift=Math.sin(q*Math.PI)*26}
  if(s.k==='fwall'){const R=s.R0*Math.max(0,1-s.t/s.W);for(const o of s.ring){o.w.x=s.c.x+Math.cos(o.a)*R;o.w.y=s.c.y+Math.sin(o.a)*R*.7;o.w.t=o.w.life*.5}
   if(!s.hit){const dx=P.x-s.c.x,dy=(P.y+8-s.c.y)/.7,D=Math.hypot(dx,dy);if(D<s.R0+6&&Math.abs(D-R)<11&&Math.abs(angDiff(Math.atan2(dy,dx),s.g))>=.42){s.hit=1;bp49Hit(e,'fwall')}}
   if(s.t>=s.W){for(const o of s.ring)o.w.t=99;C.s=null;C.gap=.25}return}
  if(s.k==='counter'){e.grdT=G.t+.2;if(!s.cw&&e.hp<s.hp0-1){s.cw={t:0};const a=Math.atan2(P.y-e.y,P.x-e.x);s.a=a;bw49(C,{k:'cone',x:e.x,y:e.y+8,a,L:84,sp:.95,life:.38});TX.push({x:e.x,y:e.y-e.h-8,v:'반격!',t:0,col:'#ff8a6a',crit:true})}
   if(s.cw){s.cw.t+=dt;if(s.cw.t>=.38){const dx=P.x-e.x,dy=P.y+8-e.y-8;if(Math.hypot(dx,dy)<90&&Math.abs(angDiff(Math.atan2(dy,dx),s.a))<1.05)bp49Hit(e,'counter');addShake(3,.2);sfx('slash');G.bp49Ct=(G.bp49Ct||0)+1;e.grdT=0;C.s=null;C.gap=.25}return}
   if(s.t>=s.W){e.grdT=0;C.s=null;C.gap=.25}return}
  if(s.k==='spiral'){if(s.t>=s.lead){const T=s.W-s.lead,nn=Math.floor((s.t-s.lead)/.11);while(s.n<nn&&s.n<18){const a=s.a0+s.n*.55;for(const d of[0,Math.PI])eShoot(e,'aproj',a+d,88,e.dmg*.55,6,3.4,{ap:'lich',nf:3,slowP:1});s.n++}if(s.t-s.lead>=T||s.n>=18){for(let i=0;i<3;i++)hz49(P.x+rand(-60,60),P.y+8+rand(-40,40),e);C.s=null;C.gap=.3}}return}
  if(s.t>=s.W+s.hold){bp49Impact(C,s);C.s=null;C.gap=.25}
  return}
 if(!bp49Ok(b)||WP||sc49()||P.dead||G.over)return;if(b.bp49N==null){b.bp49N=G.t+7;return}
 if(G.t<b.bp49N||b.act||b.st||b.stunT>0||b.frozen>0||op39On(b)||b.tgH>0||b.dfr||Math.hypot(P.x-b.x,P.y-b.y)>260)return;bp49Start(b)}
/* 바닥 층: 도넛은 어둡게 + 발밑 금빛 원, 병사 발밑 표시 */
function bp49Under(cx,cy){const C=BPC49;if(C&&C.s&&C.s.k==='donut'&&C.s.c){const c=C.s.c,X=c.x-cx,Y=c.y-cy,k=Math.min(1,C.s.t/Math.max(.1,C.s.W));lc.save();lc.fillStyle='rgba(0,0,0,'+(.15+.25*k).toFixed(3)+')';lc.beginPath();lc.rect(0,0,VW,VH);lc.ellipse(X,Y,c.r,c.r*WAR43,0,0,6.283);lc.fill('evenodd');lc.restore();const ring=WP43.f.ring,i=Math.floor(G.t*8)%ring.length;wp43Fr(ring,i,X,Y+c.r*WAR43,c.r*2,1)}
 for(const s of SOL49){if(s.spawnT>0&&s.spawnT>.35)continue;drawU('rg_mark',Math.floor(G.t*6)%4,LX(s.x),LY(s.y+s.h*.42),Math.max(16,Math.min(34,s.w*.8)),.6,0,'#6fc8ff')}}

/* ==== 매 프레임 ==== */
function v49Tick(dt){if(!G||!P||G.test)return;fl49Trail();sl49Tick(dt);id49(dt);bp49Tick(dt)}
function rec49(){const S=G.bp49S||{},H=G.bp49H||{},f=o=>Object.entries(o).map(([k,v])=>(BPN49[k]||k)+' '+v).join(', ')||'-';
 return ['지배 병사: 일으킴 '+(G.sl49N||0)+'명(정예 '+(G.sl49E||0)+') · 포효 돌격 명령 '+(G.sl49R||0)+'번 · 병사 피해는 위 목록의 "⛓️ 내 병사"',
  '저절로 발동(아가리·수확): '+(G.cx49N||0)+'번 · 불꽃: 세 번째 폭발 '+(G.fl49B||0)+' · 마무리로 터뜨림 '+(G.fl49F||0)+' · 내려찍기 '+(G.fl49S||0)+' · 돌격 불길 '+(G.fl49T||0)+'칸',
  '죽음의 기운: 안 때려서 빠짐 '+Math.round(G.id49L||0)+'%',
  '보스 연속기: '+(G.bp49C||0)+'번 · 빈틈 '+(G.bp49O||0)+'번 · 나온 모양 '+f(S)+' | 맞은 모양 '+f(H)+' · 반격 당함 '+(G.bp49Ct||0)+'번'].join('\n')}

/* ==== 글 ==== */
(function(){
 FLW.A[2]='땅에 불을 까는 길 · 여럿을 잡는다.<br>벤 자리의 불길이 오래 탄다 (모으면 더 넓고 오래). 직접 베는 피해 -30%.<br>사신의 돌격이 지나간 길에도 불이 남는다.<br>불타는 적이 죽으면 가까운 적 셋에게 옮겨붙는다.<br><span style="color:#ffb070">데스나이트 3타</span>: 불길이 지나간 자리가 불바다가 된다.';
 FLW.B[2]='칼에 불을 붙이는 길 · 하나를 태운다.<br>땅에 불이 안 남고 옮겨붙지도 않는다.<br>10초 동안 기본 공격 피해 +40%, 세 번째마다 그 적에게 큰 폭발 (돌격 게이지 +1).<br>불타는 적에게 마무리를 쓰면 불을 한 번에 터뜨려 피해 +50%.<br><span style="color:#ffb070">데스나이트 3타</span>: 한 놈에게 불꽃을 내려찍는다.';
 SK.flame.d=SK.flame.d.replace('· 3레벨이 되면 불바다 / 불꽃 검 중 하나를 고른다','· 3레벨이 되면 불바다(땅에 불, 여럿) / 불꽃 검(칼에 불, 하나) 중 하나를 고른다');
 const cx='<br>· 저주가 터질 때 2% 확률로, 고르지 않은 쪽(아가리면 수확, 수확이면 아가리)이 그 자리에서 저절로 나간다 (10초에 한 번, 이 스킬 레벨의 피해)';SK.maw.d+=cx;SK.scythe.d+=cx;
 SK.roar.d+='<br>· 지배가 주력이면: 내 병사들이 가장 강한 적 하나에게 3초 동안 달려든다 (피해 2배)';
 SK.bspike.d+='<br>· 지배가 주력이면: 내 병사 곁에서도 1.5초마다 찌른다';
 FAMN.c[3].push('얼거나 기절하거나 끌려오거나 붙잡혀 멈춘 적을 쓰러뜨리면 내 병사로 일어남 (최대 4명, 20초 · 정예는 한 명, 다음 정예를 데려올 때까지)','병사까지 합친 세기를 맞추려고 내 공격력 -12%');
 DMGN.sol49='⛓️ 내 병사';DMGN.cx49='💀 저절로 발동 (아가리·수확)';
})();
