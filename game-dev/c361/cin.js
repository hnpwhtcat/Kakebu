/* ==== v12.36.1 왕성 도입부·일기토 승리 연출 ==== */
const CSIL={a:['멈춰라. 이 문은 누구에게도 열리지 않는다.','…그 눈. 왕좌를 보러 왔군.','좋다. 군대는 물리마. 나를 넘어 봐라.'],b:['…또 너인가.','몇 번을 쓰러져도 이 길로 돌아오는군.','이번엔 끝을 내주마.'],wa:'…훌륭하다. 허나, 왕께선… 놓아주지 않으신다.',wb:'…다음에도, 이 자리에서 기다리마.'};
function csRep(){return G.csTest?!!G.csTRep:(SAVE.csMeet||0)>(G.csMet?1:0)}
function csCinEl(){let el=document.getElementById('csCin');if(el)return el;const st=document.createElement('style');st.textContent=`#csCin{position:fixed;inset:0;z-index:950;display:none;touch-action:none;user-select:none;-webkit-user-select:none}#csCin .lb{position:absolute;left:0;right:0;height:8vh;background:#000;transition:transform .45s ease}#csCin .lt{top:0;transform:translateY(-100%)}#csCin .lbb{bottom:0;transform:translateY(100%)}#csCin.cson .lb{transform:none}#csCin .sb{position:absolute;left:5%;right:5%;bottom:calc(8vh + 7%);text-align:center;opacity:0;transition:opacity .2s}#csCin .sb.on{opacity:1}#csCin .sn{font:700 13px Galmuri11,sans-serif;color:#c9a060;margin-bottom:5px;text-shadow:0 1px 0 #000}#csCin .st{display:inline-block;word-break:keep-all;text-wrap:balance;max-width:88vw;font:700 19px/1.4 Galmuri11,sans-serif;color:#f2ead8;background:rgba(8,6,12,.72);padding:8px 14px;border-radius:6px;text-shadow:0 1px 0 #000}#csCin .ti{position:absolute;left:0;right:0;top:33%;text-align:center;font:900 54px Galmuri11,serif;color:#ecc874;text-shadow:0 3px 0 #3a0808,0 0 16px #a01010;opacity:0;transform:scale(2.2);transition:transform .22s ease-out,opacity .22s}#csCin .ti.on{opacity:1;transform:scale(1)}body.csCinOn>*:not(#cv):not(#csCin):not(canvas):not(script):not(style){visibility:hidden!important}#csCin .tp{position:absolute;left:0;right:0;top:44%;text-align:center;font:900 40px Galmuri11,sans-serif;color:#fff;text-shadow:0 3px 0 #000,0 0 10px #000;display:none}#csCin .tp.on{display:block;animation:csTp .5s ease-in-out infinite alternate}@keyframes csTp{from{transform:scale(1)}to{transform:scale(1.25)}}#csCin .sk{white-space:nowrap;width:auto;min-width:max-content;line-height:1.3;overflow:visible;position:absolute;right:10px;top:calc(8vh + 10px);font:700 13px Galmuri11,sans-serif;color:#d8d0c0;background:rgba(0,0,0,.55);border:1px solid #6a5a44;border-radius:5px;padding:6px 10px}`;document.head.appendChild(st);
 el=document.createElement('div');el.id='csCin';el.innerHTML='<div class="lb lt"></div><div class="lb lbb"></div><div class="sb"><div class="sn"></div><div class="st"></div></div><div class="ti">일기토</div><div class="tp">탭!</div><button class="sk">건너뛰기 ▸▸</button>';document.body.appendChild(el);
 el.addEventListener('pointerdown',ev=>{ev.preventDefault();ev.stopPropagation();if(ev.target.classList.contains('sk'))csCinSkip();else csCinTap()});return el}
setInterval(()=>{const el=document.getElementById('csCin');if(!el)return;const on=!!(G&&G.csCin&&!G.paused&&state==='play');el.style.display=on?'block':'none';{const fd=document.getElementById('csFd');if(fd)fd.style.display=on?'block':'none'}document.body.classList.toggle('csCinOn',on)},150);
function csSub(n,t){const el=csCinEl(),b=el.querySelector('.sb');if(!t){b.classList.remove('on');return}el.querySelector('.sn').textContent=n||'';el.querySelector('.st').textContent=t;b.classList.add('on')}
function csTapP(on){csCinEl().querySelector('.tp').classList.toggle('on',!!on)}
function csTitle2(on){csCinEl().querySelector('.ti').classList.toggle('on',!!on)}
function csCinShow(on){const el=csCinEl();if(on){el.style.display='block';document.body.classList.add('csCinOn');void el.offsetWidth;el.classList.add('cson')}else{el.classList.remove('cson');csSub();csTitle2(0);csTapP(0);el.style.display='none';document.body.classList.remove('csCinOn')}}
/* 35%: 뿔나팔 · 몹 생성 멈춤 · 성문 화살표 · 걸어가는 길 */
function csFront(){const C=CSL;return{x:C.gx,y:C.gy+520}}
function csWalkStart(){const C0=CSL;snd('horn',.85);G.csW={t:0,dr:0};G.csDuel=1;
 const A=csFront(),v=P.spd||60,dx=A.x-P.x,dy=A.y-P.y,d=Math.hypot(dx,dy)||1;
 const north=P.y<C0.gy+330&&P.x>C0.x0-80&&P.x<C0.x1+80;
 if(d>25*v||north){let ux=dx/d,uy=dy/d;if(uy>-.5){uy=-.5;ux=Math.sign(ux||1)*Math.sqrt(.75)}const L=(north?16:20)*v,nx=P.x+ux*L,ny=P.y+uy*L;G.csx+=Math.round(nx-A.x);G.csy+=Math.round(ny-A.y);CSL=null;csSync()}
 for(const id in PKS){for(const o of E)if(o.pk===+id&&!o.dead)silentRemove(o);delete PKS[id]}
 csArmy();if(!SNDB.horn)snd('bossC',.6);addShake(2,.5);toast('📯 멀리서 뿔나팔이 울린다<br><small>성문 쪽으로</small>',2600);rlEv('뿔나팔 Lv'+P.lv)}
function csWalkTick(dt){const C=CSL;if(!C)return;csFlameTick();csRamAside(dt);if(csEnterNear())csEnterScene();if(G.csIn&&!G.csPyS&&!G.csCin&&G.cs>=3&&G.cs<5&&!C.py.some(q=>q.st>0))csPyShow();if(G.csPyQ&&!G.paused&&!G.csCin&&!document.getElementById('csPick')){if(G.fbOpen&&!document.getElementById('fortPick'))G.fbOpen=0;if(!G.fbOpen&&!(G.csPyW>G.t)){G.csPyW=G.t+1;csPyPick()}}if(G.csRout)for(const e of E)if(e.csGone&&!e.dead&&G.t>e.csGone&&!e.rk)silentRemove(e);
 if(G.cs===0&&G.mt>=210&&!(G.boss&&!G.boss.dead)&&!G.csW)csWalkStart();if(!G.csW)return;const W=G.csW;W.t+=dt;
 for(const e of E){if(e.dead||e.rk||e.csCh||e.d.boss||e.minion===2)continue;if(!e.csGone){e.csGone=G.t+2.4;e.fleeB=1;e.fleeT=0}else if(G.t>e.csGone)silentRemove(e)}
 const A=csFront(),d=Math.hypot(P.x-A.x,P.y-A.y);W.dr-=dt;if(W.dr<=0){const k=Math.max(0,Math.min(1,1-(d-150)/1300));W.dr=.95-.25*k;snd('skLand',.12+.5*k)}
 if(Math.abs(P.x-C.gx)<300&&P.y<C.gy+600&&P.y>C.gy+300){G.csW=null;G.cs=1;G.csT0=G.t;G.csH0=G.csHurt||0;rlEv('검은 왕성 도착')}}
function csArrowT(){const C=CSL;if(G.csCin)return null;if(G.csDoor===1&&G.cs>=3&&G.cs<5)return{x:C.gx,y:C.yT-10,on:1};if(G.csW)return{x:C.gx,y:C.gy+520,on:1};if(G.csGA&&!G.csIn&&G.cs>=3)return{x:C.gx,y:C.gy+14,on:1};if(G.cs===2&&G.csSgOn&&!onScreen(C.gx,C.ram.y,-10))return{x:C.gx,y:C.ram.y,on:0};return null}
function csArrow(){if(!G||!CSL||G.paused||G.csCin)return;const A=csArrowT();if(!A)return;const bob=Math.sin(G.t*5)*3*DPR;if(onScreen(A.x,A.y,-20)){if(!A.on)return;const x=SX(A.x),y=SY(A.y-40)+bob;ctx.save();ctx.fillStyle='#e8c070';ctx.strokeStyle='#000';ctx.lineWidth=2*DPR;ctx.beginPath();ctx.moveTo(x,y+12*DPR);ctx.lineTo(x-10*DPR,y-4*DPR);ctx.lineTo(x+10*DPR,y-4*DPR);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();return}
 const a=Math.atan2(A.y-P.y,A.x-P.x),mm=46*DPR,hx=CW/2,hy=CH/2,t2=Math.min(Math.abs((hx-mm)/Math.cos(a)),Math.abs((hy-mm)/Math.sin(a))),ax=hx+Math.cos(a)*t2+Math.cos(a)*bob,ay=hy+Math.sin(a)*t2+Math.sin(a)*bob;
 ctx.save();ctx.translate(ax,ay);ctx.rotate(a);ctx.fillStyle='#e8c070';ctx.strokeStyle='#000';ctx.lineWidth=2*DPR;ctx.beginPath();ctx.moveTo(15*DPR,0);ctx.lineTo(-9*DPR,-10*DPR);ctx.lineTo(-9*DPR,10*DPR);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore()}
/* 장면 공용 틀: csScene({d, cam:{x,y,zm,pan,bk}, ev:[{t,stop,f}], pose(t,dt), end, hush:[시작,끝]})
   세상은 멈추고 그림·말풍선·흔들림만 흐름 · 조작 잠금 · 무적 · 자동 스킬 멈춤 · 탭=다음 · 건너뛰기 · 이어하기 저장 안 함 · 기록 시간에서 뺌 */
function csScene(o){const c=Object.assign({t:0,g0:G.t,ev:[]},o);c.ev.sort((a,b)=>a.t-b.t);if(o.hush){c.ev.push({t:o.hush[0],f:()=>{G.csHush=1}});c.ev.push({t:o.hush[1],f:()=>{G.csHush=0}});c.ev.sort((a,b)=>a.t-b.t)}
 if(o.cam)G.csCam=Object.assign({cin:1,x0:o.cam.x0!=null?o.cam.x0:P.x,y0:o.cam.y0!=null?o.cam.y0:P.y,z0:ZOOM,d:1e9,t:0},o.cam);G.csCin=c;P.kx=P.ky=0;csCinShow(1);return c}
function csCinUpd(dt){const c=G&&G.csCin;if(!c)return false;if(!CSL){csCinEnd();return false}
 if(c.hold>0){c.hold-=dt;return true}if(c.wait){c.wt=(c.wt||0)+dt;if(c.wt>=c.wait){c.wait=0;if(c.onWait)c.onWait(0)}}if(!c.wait)c.t+=dt;G.t+=dt;P.inv=Math.max(P.inv,.5);P.kx=P.ky=0;updFX(dt);for(const s of SAY)s.t+=dt;SAY=SAY.filter(s=>s.t<s.life);for(const t of TX)t.t+=dt;if(G.shake>0)G.shake-=dt;if(G.flash>0)G.flash-=dt;for(const e of E)if(e.flash>0)e.flash-=dt;for(const k of SKL){if(k.rise>0)k.rise=Math.max(0,k.rise-dt);k.t=(k.t||0)+dt}
 for(const v of c.ev)if(!v.done&&c.t>=v.t){v.done=1;try{v.f()}catch(_){}}
 if(c.pose)try{c.pose(c.t,dt)}catch(_){}if(c.t>=c.d)csCinEnd();return true}
function csCinTap(){const c=G&&G.csCin;if(!c)return;if(c.wait){c.wait=0;if(c.onWait)c.onWait(1);return}const n=c.ev.find(v=>v.stop&&v.t>c.t+.05);c.t=n?n.t:c.d}
function csCinSkip(){const c=G&&G.csCin;if(c){c.wait=0;c.t=c.d}}
function csCinEnd(){const c=G.csCin;if(!c)return;c.t=Math.max(c.t,c.d);for(const v of c.ev)if(!v.done){v.done=1;try{v.f()}catch(_){}}if(c.pose)try{c.pose(c.d,0)}catch(_){}G.csCin=null;G.csHush=0;if(G.csCam&&G.csCam.cin)G.csCam=null;csCinShow(0);P.inv=Math.max(P.inv,1);
 const dG=G.t-c.g0;for(const k of ['csT0','csT1','csT2','csT3','csT4','csChT','csGT'])if(G[k]&&G[k]<=c.g0)G[k]+=dG;if(c.end)try{c.end()}catch(_){}}
function csCinCam(cam){const c=G.csCin;if(!c){G.csCam=null;return null}const t=c.t,sm=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)};
 if(cam.keys){const K=cam.keys;let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[Math.min(i+1,K.length-1)],u=b===a?1:sm((t-a[0])/(b[0]-a[0])),vx=k=>k[1]==null?P.x:k[1],vy=k=>k[2]==null?P.y:k[2];
  let x=vx(a)+(vx(b)-vx(a))*u,y=vy(a)+(vy(b)-vy(a))*u,zf=a[3]+(b[3]-a[3])*u;if(cam.bk!=null&&t>cam.bk){const q=sm((t-cam.bk)/(cam.bkd||.7));x+=(P.x-x)*q;y+=(P.y-y)*q;zf+=(1-zf)*q}
  const z=Math.round(cam.z0*zf*20)/20;if(ZOOM!==z){ZOOM=z;resize()}return{x,y}}let k=sm(t/cam.pan),x=cam.x0+(cam.x1-cam.x0)*k,y=cam.y0+(cam.y1-cam.y0)*k;
 if(cam.mv){const q=sm((t-cam.mv[0])/(cam.mv[1]-cam.mv[0]));x+=(cam.mv[2]-cam.x1)*q;y+=(cam.mv[3]-cam.y1)*q}
 if(cam.bk!=null&&t>cam.bk){const q=sm((t-cam.bk)/.7);x+=(P.x-x)*q;y+=(P.y-y)*q}
 if(cam.zm){const zk=cam.bk!=null&&t>cam.bk?1-sm((t-cam.bk)/.7):k,z=Math.round((cam.z0+(cam.zm-cam.z0)*zk)*20)/20;if(ZOOM!==z){ZOOM=z;resize()}}
 return{x,y}}
const csSm=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)};
/* 도착: 카메라 → 창 구르기 → 앞줄이 갈라지고 적장이 걸어 나옴 → 대사 → 일기토 */
function csIntroStart(){const C=CSL;if(!C)return;const rep=csRep();if(!G.csTest&&!G.csMet){G.csMet=1;SAVE.csMeet=(SAVE.csMeet||0)+1;save()}
 const t=ED.sKnight?'sKnight':'gknight';G.elX=1;const e=spawnE(t,C.gx,C.gy+CSRY[0]-28);G.elX=0;if(!e)return;e.csCh=1;e.spawnT=0;e.noxp=0;e.hp=e.max=Math.max(2500,Math.min(7000,skBase()*150))*SVe('ehp')/100;e.dmg*=1.1;e.f=1;G.csCh=e;G.csChS=1;G.csChT=0;rlEv('적장 등장');
 const ey0=C.gy+CSRY[0]-28,ey1=C.gy+CSRY[0]+44,px1=C.gx,py1=C.gy+CSRY[0]+128,px0=P.x,py0=P.y;
 const fr=E.filter(o=>!o.dead&&o.rk===1&&Math.abs(o.x-C.gx)<44);for(const o of fr){o.cx0=o.x;o.cx1=C.gx+Math.sign(o.x-C.gx||1)*(44+Math.abs(o.x-C.gx)*.35)}
 const T=rep?{pan:1,st:[1.1],pt:1.4,w0:1.5,w1:2.6,ln:[2.7,3.8,4.9],sw:6,bk:6.1,d:6.9}:{pan:1.8,st:[2,2.6],pt:3.1,w0:3.3,w1:4.9,ln:[5.1,6.6,8.1],sw:9.6,bk:9.8,d:10.6};
 const L=rep?CSIL.b:CSIL.a,ev=[];
 T.st.forEach(s=>ev.push({t:s,f:()=>{addShake(2.2,.18);snd('skLand',.75)}}));
 ev.push({t:T.pt,f:()=>snd('rattle',.5)});
 L.forEach((s,i)=>ev.push({t:T.ln[i],stop:1,f:()=>{csSub('적장',s);if(i===1){say(P,'…','hero',1.4);if(P.s2un&&!P.bare)csFlame(0)}}}));
 ev.push({t:T.sw,stop:1,f:()=>{csSub();e.flash=.25;snd('swing',.8);snd('bossC',.5);csTitle2(1);addShake(3,.3)}});
 ev.push({t:T.d-.15,f:()=>csTitle2(0)});
 csScene({k:'intro',d:T.d,ev,hush:[0,T.st[0]-.05],cam:{bk:T.sw+.05,bkd:.6,keys:rep?[[0,null,null,1],[.9,C.gx,C.gy+70,.55],[1.5,C.gx,C.gy+340,.65],[2.6,C.gx,C.gy+CSRY[0]+86,1.45]]:[[0,null,null,1],[1.7,C.gx,C.gy+70,.55],[2.1,C.gx,C.gy+70,.55],[3.1,C.gx,C.gy+330,.6],[4.4,C.gx,C.gy+360,.75],[5,C.gx,C.gy+CSRY[0]+86,1.45]]},pose:(t,dt)=>{const sm=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)};
   const pk=sm(t/(T.pan*.9));if(Math.hypot(P.x-px1,P.y-py1)>2&&t<T.pan){P.moving=true;P.walkPh=(P.walkPh||0)+dt*(P.spd||60)/30;P.f=px1<P.x?-1:1}else P.moving=false;P.x=px0+(px1-px0)*pk;P.y=py0+(py1-py0)*pk;
   const q=sm((t-T.pt)/.5);for(const o of fr)o.x=o.cx0+(o.cx1-o.cx0)*q;
   const w=Math.max(0,Math.min(1,(t-T.w0)/(T.w1-T.w0)));e.y=ey0+(ey1-ey0)*w;e.x=C.gx;e.mv=w>0&&w<1;e.f=P.x<e.x?-1:1},end:()=>{e.spawnT=0;e.mv=false;G.csChT=G.t;P.moving=false}})}
/* 적장을 쓰러뜨림: 느린 화면 → 마지막 말 → 내 편으로 일어남 → 병사 동요 → 뿔나팔·함성 → 1진 전체 돌격 */
function csWinStart(){const C=CSL;const rep=csRep(),ch=G.csCh,x=ch?ch.x:C.gx,y=ch?ch.y:C.gy+400;G.smR=.5;rlEv('적장 일기토 '+Math.round(G.t-(G.csChT||G.t))+'초');
 const T=rep?{ln:.4,ri:1.7,bk:1.9,hn:2.4,go:2.9,d:3.4}:{ln:.4,ri:2.6,bk:2.9,hn:3.7,go:4.4,d:5.2};
 const R1=E.filter(o=>!o.dead&&o.rk===1);for(const o of R1)o.cy0=o.y;const ev=[];
 ev.push({t:T.ln,stop:1,f:()=>csSub('적장',rep?CSIL.wb:CSIL.wa)});
 ev.push({t:T.ri,stop:1,f:()=>{csSub();csArmyFill(1,x,y);FX.push({k:'spr',set:'hrev',x,y:y+10,w:46,t:0,life:1.2,bot:1,add:1});snd('skCorpse',.9);snd('rattle',.6)}});
 ev.push({t:T.bk,f:()=>{const L=R1.filter(o=>!o.dead).sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x)).slice(0,2);L.forEach((o,i)=>SAY.push({o,txt:i?'…!':'적장께서…!',kind:'elite',t:0,life:1.5,x:o.x,y:o.y}))}});
 ev.push({t:T.hn,stop:1,f:()=>{snd('bossC',.75);snd('roarA',.55);addShake(2.5,.4)}});
 ev.push({t:T.go,f:()=>{G.csDuel=2;csWake(1,true);addShake(4,.5);snd('skLand',.8);toast('⚔️ <b>1진 돌격!</b>',1600)}});
 for(const q of SAY)if(q.o===ch)q.t=q.life;
 csScene({k:'win',d:T.d,ev,hush:[T.ln+.2,T.hn-.02],cam:{bk:T.go,bkd:.45,keys:[[0,null,null,1],[.4,(x+P.x)/2,(y+P.y)/2,1.4],[T.ri-.25,(x+P.x)/2,(y+P.y)/2,1.4],[T.ri+.15,x,y-4,1.7],[T.bk,x,y-4,1.7],[T.hn,C.gx,(y+C.gy+CSRY[0]+18)/2,.62]]},pose:(t)=>{const q=Math.max(0,Math.min(1,(t-T.bk)/.35));for(const o of R1)if(!o.dead&&o.rkW&&o.cy0!=null)o.y=o.cy0-8*q},end:()=>{G.csDuel=2;P.inv=Math.max(P.inv,.6);csDkForce()}})}
/* 문지기: 마지막 열이 무너지면 성문 뒤에서 쿵… 쿵… → 문이 열리고 문짝을 든 거인이 걸어 나옴 → 등 뒤에서 성문이 쾅, 빗장 → "여긴… 못… 지나간다." */
function csGkScene(b){const C=CSL;if(!C||!b)return;const rep=csRep(),T=rep?{st:[.5],h:.9,o:1.1,w0:1.2,w1:2.2,c:2.3,s:2.45,ln:2.7,d:4.4}:{st:[1.1,1.9],h:2.5,o:2.8,w0:2.9,w1:4.3,c:4.4,s:4.6,ln:5,d:7};
 const y1=C.gy+70,y0=C.gy+6;b.csHide=1;b.x=C.gx;b.y=y0;b.f=1;const ev=[];
 T.st.forEach((s,i)=>ev.push({t:s,f:()=>{addShake(2+i,.2);snd('skLand',.8+i*.1)}}));
 ev.push({t:T.h,f:()=>{C.gateP.k='gateH';snd('rattle',.5)}});ev.push({t:T.o,f:()=>{C.gateP.k='gateO'}});ev.push({t:T.w0,f:()=>{b.csHide=0}});
 ev.push({t:T.c,f:()=>{C.gateP.k='gateH'}});ev.push({t:T.s,f:()=>{C.gateP.k='gate0';addShake(4,.35);snd('skLand',1);sfx('boom')}});
 ev.push({t:T.ln,stop:1,f:()=>csSub('문지기','여긴… 못… 지나간다.')});ev.push({t:T.d-.2,f:()=>csSub()});
 csScene({k:'gk',d:T.d,ev,hush:[0,T.st[0]-.05],cam:{bk:T.d-.65,keys:[[0,null,null,1],[1,C.gx,C.gy+30,.7],[T.w1,C.gx,C.gy+40,.75],[T.ln-.1,C.gx,C.gy+62,1.45]]},pose:t=>{const q=Math.max(0,Math.min(1,(t-T.w0)/(T.w1-T.w0)));b.y=y0+(y1-y0)*q;b.mv=q>0&&q<1;b.f=1},end:()=>{b.csHide=0;b.y=y1;b.mv=false;b.spawnT=0;csGateSync()}})}
/* 성문 단계 (HAN): 문지기가 쓰러지면 공성추로 성문 공격 개시 → 마법 결계라 시간이 걸림 → 그동안 뒤에서 원군 → "성문이 뚫렸다!!!" → 처음으로 입성 */
/* 공성추 한 번의 타격 (HAN 12-31: 극적으로): 성문이 다 보이는 자리에서 천천히 물러남 → 짧은 멈춤 → 가속 돌진 → 멈칫(타격 칸) + 흔들림 + 결계 번쩍 + 먼지 → 반동으로 밀려남 → 제자리로. 간격 5초 → 2.5초 */
const CSRM={rest:58,back:82,rec:34,b:.9,p:.25,c:.35,h:.09,r:.35};
function csRamCyc(u,Tc,far){const Q=CSRM,bk=far||Q.back,t1=Q.b,t2=t1+Q.p,t3=t2+Q.c,t4=t3+Q.h,t5=t4+Q.r,sm=csSm;
 if(u<t1){const s=u/t1;return{oy:Q.rest+(bk-Q.rest)*sm(s),k:'rp'+(4-Math.floor(u*8)%5)}}
 if(u<t2)return{oy:bk,k:'rp0'};
 if(u<t3){const s=(u-t2)/Q.c;return{oy:bk*(1-s*s),k:s>.75?'rr2':'rp'+Math.floor(s*10)%5}}
 if(u<t4)return{oy:0,k:'rr3',hit:1};
 if(u<t5){const s=(u-t4)/Q.r;return{oy:Q.rec*(1-(1-s)*(1-s)),k:s<.5?'rr4':'rr5'}}
 const s=Math.min(1,(u-t5)/Math.max(.3,Tc-t5));return{oy:Q.rec+(Q.rest-Q.rec)*sm(s),k:s<1?'rp'+(4-Math.floor(u*5)%5):'rp0'}}
function csRamCycT(){return CSRM.b+CSRM.p+CSRM.c+CSRM.h+CSRM.r}
function csRamHit(big){const C=CSL,R=C.ram,on=G.csCin||onScreen(C.gx,C.gy,0);C.sgHf=G.t+(big?.3:.18);
 if(on){addShake(big?4:2.4,big?.25:.14);if(!snd('ram_hit',big?.85:.6))snd('skLand',big?1:.75);if(!G.csBrk)snd('barrier_crack',.35,500);sfx('boom');for(const dx of[-34,34])FX.push({k:'spr',set:'dsmoke',x:C.gx+dx,y:C.gy+4,w:40,t:0,life:.5,bot:1})}else{snd('skLand',.22);addShake(.45,.08)}}
function csRamSet(o){const R=CSL.ram;R.oy=o.oy;R.ck=o.k}
function csSiegeScene(){const C=CSL,R=C.ram,rep=csRep(),w=rep?.5:.9,T=rep?{d:3.2,ln:2.1}:{d:4.6,ln:w+csRamCycT()+.15},ev=[];
 const K=SKL.filter(k=>k.cs36&&!k.dead);for(const k of K){k.cx0=k.x;k.cy0=k.y}const slot=i=>({x:C.gx+(i%3-1)*16,y:R.y+(R.oy||0)+12+Math.floor(i/3)*10});R.oy=CSRM.rest;R.ck='rp0';
 ev.push({t:.1,f:()=>{P.atkT=0;P.f=1;snd('swing',.7);snd('rattle',.6)}});
 ev.push({t:w+CSRM.b+CSRM.p+CSRM.c,f:()=>csRamHit(1)});
 ev.push({t:T.ln,stop:1,f:()=>csSub('','마법으로 지켜지고 있다…!')});ev.push({t:T.d-.2,f:()=>csSub()});
 csScene({k:'siege',d:T.d,ev,cam:{bk:T.d-.6,keys:[[0,null,null,1],[w,C.gx,C.gy+40,.85],[w+1.4,C.gx,C.gy+30,1.05]]},
  pose:t=>{const g=csSm(t/w);K.forEach((k,i)=>{if(k.dead)return;const a=slot(i);k.x=k.cx0+(a.x-k.cx0)*g;k.y=k.cy0+(a.y-k.cy0)*g;k.f=1;k.mv=g<1});
   if(t<w){R.oy=CSRM.rest;R.ck='rp0';return}csRamSet(csRamCyc(t-w,5))},end:()=>{C.rmU=csRamCycT();R.oy=CSRM.rec;R.ck=null}})}
const CSSG=['ghoul','mSquire','bshield','archer','fsoldier','mDig'];
function csSiegeTick(dt,done){const C=CSL,R=C.ram;
 if(!G.csSgOn){if(!R.at)return;if(csArmyN()<3)csArmyFill(3-csArmyN(),C.gx,R.y+46);G.csSgOn=1;G.csSgP=0;G.csSgE=0;G.csSgH=0;rlEv('성문 공격 개시');csSiegeScene();return}
 if(G.csBrk)return;
 R.y=C.gy+36;R.at=true;G.csSgE+=dt;
 if(!G.csSgH&&G.csSgE>1.2){G.csSgH=1;snd('bossC',.75);addShake(2,.4);toast('📯 <b>원군이다!</b> 공성추를 지켜라!',2800);csDkForce()}
 const ry=R.y+(R.oy||0),bl=E.some(e=>!e.dead&&e.csRamT&&e.spawnT<=0&&Math.hypot(e.x-C.gx,e.y-(ry+16))<36);R.cf=null;C.sgBl=bl;if(bl)G.csBlT=(G.csBlT||0)+dt;
 if(!bl)G.csSgP+=dt/48;G.csSgP=Math.min(1,Math.max(G.csSgP,G.csSgE/100));G.mt=Math.max(G.mt,300+15*G.csSgP);
 /* 타격 주기: 막히면 그 자리에 멈춤(소리도 멈춤) */
 const Tc=5-2.5*Math.min(1,G.csSgP);if(R.oy==null)R.oy=CSRM.rest;if(C.rmU==null)C.rmU=0;
 if(!bl){const u0=C.rmU;let u=u0+dt;const th=CSRM.b+CSRM.p+CSRM.c;if(u0<th&&u>=th)csRamHit(0);if(u>=Math.max(Tc,csRamCycT()+.3))u=0;C.rmU=u;csRamSet(csRamCyc(u,Tc))}else R.ck=R.ck&&R.ck.startsWith('rp')?'rp0':R.ck;
 if(G.csSgH){C.sgSp=(C.sgSp||0)-dt;if(C.sgSp<=0){C.sgSp=1.05;if(E.filter(e=>!e.dead&&e.csSg&&!e.elite&&!e.d.elite).length<(elCnt()>=2?8:12)){let t=CSSG.filter(k=>ED[k])[Math.random()*CSSG.length|0]||'ghoul';const el=elCnt()<2&&Math.random()<.07&&ED.gknight;if(el)t='gknight';
   const x=clamp(P.x+rand(-150,150),C.x0-40,C.x1+40),y=Math.max(P.y+VH/2+30,C.gy+190);G.elX=el?1:0;const e=spawnE(t,x,y);G.elX=0;if(e){e.csSg=1;e.cs36=1;e.og='i';if(!el&&Math.random()<.28)e.csRamT=1}}}}
 if(G.csSgP>=1)csBreachScene(done)}
/* 마지막 타격: 카메라가 성문으로 → 결계가 사라짐 → 빗장 금 간 칸 → 가장 멀리 물러남 → 소리가 끊기고 느린 돌진 → 부서지는 칸 + 강한 흔들림 + 먼지 → 부서진 성문 → "성문이 뚫렸다!!!" */
function csBreachScene(done){const C=CSL,R=C.ram;if(G.csBrk)return;G.csBrk=1;C.sgBl=0;
 for(const e of E)if(!e.dead&&!e.d.boss&&!e.rk&&e.csSg){e.fleeB=1;e.fleeT=0;e.csRamT=0;e.csGone=G.t+3}
 const rep=csRep(),T=rep?{fa:.45,bk:.8,bd:1.4,hu:1.9,ch:2.5,d:4.6}:{fa:.95,bk:1.4,bd:2.1,hu:2.9,ch:3.6,d:5.9},far=118,y0=R.oy||CSRM.rest,ev=[];
 ev.push({t:T.fa,f:()=>{if(!snd('barrier_shatter',.75))snd('k_spark',.7);snd('skLand',.5);addShake(1.5,.2)}});
 ev.push({t:T.ch,f:()=>{R.oy=0;R.ck='rr3';G.csSgP=1;G.csSgOn=0;R.cf=null;C.sgHf=0;C.gbT=G.t+.45;done();addShake(8,.9);sfx('boom');if(!snd('gate_burst',.95))snd('bossC',.9);G.flash=Math.max(G.flash||0,.22);for(const dx of[-46,-18,18,46])FX.push({k:'spr',set:'dsmoke',x:C.gx+dx,y:C.gy+2,w:52,t:0,life:.7,bot:1});csTitle3('성문이 뚫렸다!!!')}});
 ev.push({t:T.d-.3,f:()=>csTitle3()});
 csScene({k:'breach',d:T.d,ev,hush:[T.hu,T.ch],cam:{bk:T.d-.5,keys:[[0,null,null,1],[T.fa-.3,C.gx,C.gy+45,.9],[T.bd,C.gx,C.gy+75,.82],[T.hu,C.gx,C.gy+75,.82],[T.ch,C.gx,C.gy+30,1.1],[T.ch+.6,C.gx,C.gy+35,1.05]]},
  pose:t=>{if(t>=T.fa&&C.brS==null)C.brS=G.t;if(G.csGate)csGateSync();
   if(t<T.bk){R.oy=y0;R.ck='rp0'}else if(t<T.bd){const s=(t-T.bk)/(T.bd-T.bk);R.oy=y0+(far-y0)*csSm(s);R.ck='rp'+(4-Math.floor(t*6)%5)}
   else if(t<T.hu){R.oy=far;R.ck='rp0'}else if(t<T.ch){const s=(t-T.hu)/(T.ch-T.hu);R.oy=far*(1-s*s*s);R.ck=s>.8?'rr2':'rp'+Math.floor(s*8)%5}
   else{const s=Math.min(1,(t-T.ch)/.5);R.oy=s<.18?0:CSRM.rec*csSm((s-.18)/.82);R.ck=s<.18?'rr3':s<.5?'rr4':'rr5'}},
  end:()=>{G.csBrk=2;R.ck=null;csTitle3();G.csRout=G.t+6;G.csGA=1;
   for(const e of E)if(!e.dead&&!e.d.boss&&!e.rk){e.fleeB=1;e.fleeT=0;e.csRamT=0;e.csGone=G.t+3}
   toast('<b style="font-size:22px;color:#ffd890">성문이 뚫렸다!!!</b><br><small>봉인 기둥 셋을 부수면 왕좌의 방이 열린다</small>',3000)}})}
function csTitle3(t){const el=csCinEl().querySelector('.ti');if(!t){el.classList.remove('on');setTimeout(()=>{if(!el.classList.contains('on')){el.textContent='일기토';el.style.cssText=''}},400);return}el.textContent=t;el.style.cssText='font-size:30px;white-space:nowrap;top:68%;letter-spacing:1px';el.classList.add('on')}
/* 성문이 뚫린 뒤: 공성추는 옆으로 비킴 */
function csRamAside(dt){const C=CSL,R=C&&C.ram;if(!R||!G.csGate||(R.ox||0)>=72)return;R.ox=Math.min(72,(R.ox||0)+dt*34);R.oy=Math.min(R.oy||0,CSRM.rec);R.mv=R.ox<72?1:0}
function csRamAI(e,dt){const C=CSL;if(!C||G.cs!==2||G.csGate){e.csRamT=0;return false}const R=C.ram,tx=C.gx+(e.x<C.gx?-15:15),ty=R.y+(R.oy||0)+20,dx=tx-e.x,dy=ty-e.y,d=Math.hypot(dx,dy);
 if(d>5){const sp=(e.sp||40)*(e.slow?.6:1);e.x+=dx/d*Math.min(d,sp*dt);e.y+=dy/d*Math.min(d,sp*dt);e.mv=true;e.f=dx<0?-1:1;e.act=null}else{e.mv=false;e.f=C.gx<e.x?-1:1;e.rmT=(e.rmT||0)+dt;if(!e.act&&e.rmT>1.1){e.rmT=0;e.act='atk';e.at=0;e.ad=.6;e.hitAt=9;e.hitDone=true}if(e.act){e.at+=dt;if(e.at>=e.ad)e.act=null}}return true}
/* 입성: 부서진 성문 앞에 서면 → 내 해골들이 양옆으로 먼저 달려 들어가고 → 내가 걸어 들어감 → 카메라가 안뜰을 비춤 */
function csEnterNear(){const C=CSL;return G.cs>=3&&G.csGate&&!G.csIn&&!G.csEnt&&!G.csCin&&G.csBrk!==1&&Math.abs(P.x-C.gx)<64&&P.y<C.gy+80&&P.y>C.gy-30}
function csEnterScene(){const C=CSL;if(G.csEnt)return;G.csEnt=1;const rep=csRep(),d=rep?2.6:3.8,K=SKL.filter(k=>k.cs36&&!k.dead);for(const k of K){k.cx0=k.x;k.cy0=k.y}const px=P.x,py=P.y,ty=C.gy-165,ev=[];
 ev.push({t:.15,f:()=>{snd('roarA',.6);snd('rattle',.9);addShake(2,.3)}});
 csScene({k:'enter',d,ev,cam:{bk:d-.7,keys:[[0,null,null,1],[d*.35,C.gx,C.gy-40,.9],[d-.7,C.gx,C.gy-170,.85]]},
  pose:(t,dt)=>{const r=Math.min(1,t/(d*.55));K.forEach((k,i)=>{if(k.dead)return;const side=i%2?1:-1,lx=C.gx+side*(10+((i>>1)%3)*9),ly=ty-((i>>1)%3)*12,q=Math.min(1,Math.max(0,(t-.05*i)/(d*.5)));const s=q*q*(3-2*q);
    const mx=q<.5?k.cx0+(C.gx+side*14-k.cx0)*(s*2):C.gx+side*14+(lx-C.gx-side*14)*((s-.5)*2),my=k.cy0+(ly-k.cy0)*s;k.x=mx;k.y=my;k.mv=q<1;k.f=side});
   const g=Math.max(0,Math.min(1,(t-d*.3)/(d*.6))),e=g*g*(3-2*g);P.x=px+(C.gx-px)*e;P.y=py+(C.gy-135-py)*e;P.moving=g>0&&g<1;if(P.moving){P.walkPh=(P.walkPh||0)+dt*2;P.f=C.gx<P.x?-1:1}},
  end:()=>{P.moving=false}})}
/* 왕좌의 방 입장: 등 뒤에서 문이 쾅 → 정적 → 횃불이 문에서 왕좌까지 하나씩 → "…또 하나, 앉으러 왔는가." */
function csThroneScene(){const C=CSL;if(!C)return;if(G.boss)G.boss.spawnT=0;csGateSync();const rep=csRep(),T=rep?{sl:.2,ti:.6,te:1.8,ln:2.1,d:3.8}:{sl:.3,ti:1.4,te:3.6,ln:3.9,d:6.2};
 const br=C.pcs.filter(p=>p.brz).sort((a,b)=>b.y-a.y),y0=br.length?br[0].y+1:C.yT,y1=br.length?br[br.length-1].y-1:C.tyT;G.csTorch=y0+9999;C.doorP.k='dr1';const ev=[];
 ev.push({t:T.sl,f:()=>{C.doorP.k='dr2';addShake(5,.4);sfx('boom');snd('skLand',.9)}});
 br.forEach((p,i)=>ev.push({t:T.ti+(T.te-T.ti)*i/Math.max(1,br.length-1),f:()=>{G.csTorch=p.y-1;snd('skDash',.25)}}));
 ev.push({t:T.ln,stop:1,f:()=>csSub('묶인 왕','…또 하나, 앉으러 왔는가.')});ev.push({t:T.d-.2,f:()=>csSub()});
 csScene({k:'throne',d:T.d,ev,hush:[T.sl+.15,T.ti-.02],cam:{bk:T.d-.8,keys:[[0,null,null,1],[T.sl,C.gx,C.yT-20,1.15],[T.ti,C.gx,C.yT-60,.8],[T.te+.3,C.gx,C.tyT+130,.8],[T.ln,C.gx,C.tyT+80,1.45]]},end:()=>{G.csTorch=null;csGateSync()}})}
/* 왕이 일어날 때: 마지막 사슬이 끊기면 정적 → 천천히 일어섬 → "…드디어, 일어설 수 있군." */
function csKingScene(e,fin){const C=CSL;if(!C){fin();return}e.spawnT=0;const rep=csRep(),T=rep?{ri:.5,ln:2.4,d:4}:{ri:1.3,ln:4.2,d:6.2},ev=[];
 ev.push({t:.05,f:()=>{addShake(5,.5);sfx('boss')}});
 ev.push({t:T.ri,f:()=>{e.seat=0;e.brT=G.t;e.brD=rep?.28:.42;csGateSync();snd('rattle',.9)}});
 ev.push({t:T.ln,stop:1,f:()=>csSub('묶인 왕','…드디어, 일어설 수 있군.')});ev.push({t:T.d-.2,f:()=>csSub()});
 csScene({k:'king',d:T.d,ev,hush:[.4,T.ri-.02],cam:{bk:T.d-.7,keys:[[0,null,null,1],[.8,e.x,e.y+10,1.3],[T.ri,e.x,e.y+2,1.75],[T.ln,e.x,e.y-4,1.95]]},end:()=>{if(e.seat){e.seat=0;e.brT=G.t}csGateSync();fin();csDkForce();if(P.dkT>0){P.csDkL=1;csFlame(1);TX.push({x:P.x,y:P.y-40,v:'🔥 남은 힘을 전부 태운다',t:0,col:'#9fd0ff',crit:true})}}})}
/* 데스나이트 "남은 힘을 전부 태운다" (왕성, 성 발견 뒤): 게이지 1.5배·안 줄어듦 · 단계마다 변신 +10%(최대 +30%) · 결정적 순간 변신 · 마지막 변신은 왕이 쓰러질 때까지 */
function csDkM(){return G&&G.cast&&G.cs>=1?1+.1*csDkSt():1}
function csDkSt(){return Math.min(3,(G.csRk>=4||G.cs>=2?1:0)+(G.csGate?1:0)+(G.cs>=5?1:0))}
function csDkForce(){if(!P||!P.s2un||P.bare||P.dead||P.riseT>0||G.test)return;if(P.dkT>0)P.dkT=Math.max(P.dkT,(P.dkDur||20)*csDkM());else{P.dkRdy=0;P.awkG=0;startDK()}}
function csFlame(big){FX.push({k:'spr',set:'awkB',x:P.x,y:P.y+4,w:big?60:46,t:0,life:.5,add:1,bot:1});FX.push({k:'spr',set:'gring',x:P.x,y:P.y+11,w:big?52:40,t:0,life:.6,add:1,bot:1,fol:1,ox:0,oy:11})}
function csFlameTick(){if(!G.cast||G.cs<1||G.csCin)return;const s=csDkSt();if(s>(G.csFl||0)){G.csFl=s;if(P.s2un&&!P.bare){csFlame(1);TX.push({x:P.x,y:P.y-36,v:'🔥 남은 힘이 타오른다',t:0,col:'#9fd0ff'});snd('skDk',.4)}}}
/* 왕이 쓰러질 때: 불꽃이 꺼지고 → "…이제, 네가 앉을 차례다." */
function csFade(v){let el=document.getElementById('csFd');if(!el){el=document.createElement('div');el.id='csFd';el.style.cssText='position:fixed;inset:0;z-index:949;background:#000;pointer-events:none;opacity:0';document.body.appendChild(el)}el.style.opacity=String(Math.max(0,Math.min(1,v)))}
/* 왕이 쓰러지면: 남은 이펙트·말풍선을 지우고 화면을 잠깐 어둡게 → 왕의 시체와 나를 왕좌 바로 아래로 → 왕좌·시체·나를 한 화면에 */
function csKingDeadScene(o){const C=CSL;if(!C)return;G.csKD=1;const rep=csRep(),kn=typeof dkVis==='function'&&dkVis()&&!P.bare,ev=[];
 P.dkFx=null;G.dkDim=0;SAY.length=0;TX.length=0;FX.length=0;if(typeof LFX!=='undefined')LFX.length=0;
 const cx=C.gx,cy=C.tyT+92,px1=cx+28,py1=cy+26,fo=rep?.25:.35,camK=[[0,null,null,1],[fo-.02,null,null,1],[fo+.02,cx,cy-18,1.25]];
 const move=()=>{for(const c of CORPSE)if(c.bs==='bk'){c.x=cx;c.y=cy}if(G.boss&&G.boss.dead){G.boss.x=cx;G.boss.y=cy}P.x=px1;P.y=py1;P.f=-1;P.moving=false;for(const k of SKL)if(k.cs36&&!k.dead){k.x=cx+(k.x<cx?-60:60)+rand(-10,10);k.y=cy+50+rand(-10,10)}};
 ev.push({t:0,f:()=>csFade(0)});ev.push({t:fo,f:()=>{move();csFade(1)}});
 if(!kn){const d=rep?3.6:4.6;ev.push({t:fo+.1,f:()=>{P.csDkL=0;if(P.dkT>0)endDK();snd('rattle',.5)}});ev.push({t:fo+1,stop:1,f:()=>csSub('묶인 왕','…이제, 네가 앉을 차례다.')});ev.push({t:d-.2,f:()=>csSub()});
  csScene({k:'kdead',d,ev,hush:[.2,fo+1],cam:{bk:d-.6,keys:camK.concat([[fo+1,cx,cy-16,1.35]])},pose:t=>{csFade(t<fo?t/fo:Math.max(0,1-(t-fo)/.4));if(t>fo)P.f=-1},end:()=>{P.csDkL=0;P.moving=false;csFade(0)}});return}
 /* 데스나이트: 무릎 (위 1,2,3,4,6,5) → 아래 1에서 불이 꺼지고 왕의 마지막 말 → 고개를 들어 왕좌를 올려다봄, 불이 다시 (아래 4,5) → 일어섬 (아래 6) */
 const T=rep?{k0:.7,kd:.12,ln:1.55,up:4.1,d:5}:{k0:.85,kd:.15,ln:1.95,up:5.1,d:6.1},kEnd=T.k0+T.kd*6;
 ev.push({t:T.k0,f:()=>{snd('rattle',.5)}});ev.push({t:kEnd-.05,f:()=>{addShake(1.2,.15);snd('skLand',.45)}});
 ev.push({t:kEnd+.1,f:()=>{G.csKnOut=1;snd('k_spark',.25)}});
 ev.push({t:T.ln,stop:1,f:()=>csSub('묶인 왕','…이제, 네가 앉을 차례다.')});ev.push({t:T.up-.1,f:()=>csSub()});
 ev.push({t:T.up+.12,f:()=>{G.csKnOut=0;csFlame(0);snd('roarA',.25)}});
 csScene({k:'kdead',d:T.d,ev,hush:[.2,T.up],cam:{bk:T.d-.5,keys:camK.concat([[T.ln,cx,cy-16,1.35],[T.up+.3,cx,cy-24,1.3]])},
  pose:(t,dt)=>{csFade(t<fo?t/fo:Math.max(0,1-(t-fo)/.4));if(t>fo)P.f=-1;
   let f=null;if(t>=T.k0){f=Math.min(5,Math.floor((t-T.k0)/T.kd));if(t>=kEnd)f=6;if(t>=T.up)f=Math.min(9,7+Math.floor((t-T.up)/.2))}else if(t<fo)f=null;G.csKn=f==null?null:{f,fl:P.f<0}},
  end:()=>{P.csDkL=0;P.moving=false;G.csKn=null;G.csKnOut=0;csFade(0)}})}
/* 산사태 (v12.36.1, HAN): 캐릭터 레벨에 비례 · Lv10 1200% → Lv20 1700% (레벨당 +50%) → 그 뒤 +30% · 쿨타임 22 → 20초 · 길이·폭·기절은 Lv10~20 사이 옛 Lv1~Lv3 값 · 끝 폭발 Lv15부터 · 보스 80% */
function lsQ(){return Math.max(0,Math.min(1,((P&&P.lv||10)-10)/10))}
function lsM(){const v=P&&P.lv||10;return v<=10?12:v<=20?12+.5*(v-10):17+.3*(v-20)}
function lsCd(){return 22-2*lsQ()}
function lsRW(a){return a[0]+(a[2]-a[0])*lsQ()}
function lsL(){const v=P&&P.lv||10;return v>=15?2:v>=12?1:0}
function csUpOne(){const L=Object.keys(P.subs).filter(k=>k!=='landslide'&&SK[k]&&P.subs[k]>0&&P.subs[k]<Math.min(5,skCap(k)));if(!L.length)return '';const k=L[Math.random()*L.length|0];P.subs[k]++;recalc();try{updSkillBtns()}catch(_){}return SK[k].n+' Lv'+P.subs[k]}
/* 무릎 꿇는 데스나이트 (왕이 쓰러질 때): HAN 그림 10칸 · 계열별 칼·눈 색 · 1~2칸은 발, 3칸부터 칼끝 기준 */
const KN36=__KN36__,KN36I=new Image();KN36I.src='assets/kn36.webp?v=kn1';
function drawKneel(){const q=G.csKn;if(!q||!KN36I.complete||!KN36I.naturalWidth)return false;const p=dkP&&dkP()||'b',L=KN36[p]||KN36.b,f=L[Math.max(0,Math.min(9,q.f|0))],s=1/2.31,X=LX(P.x),Y=LY(P.y+12);
 ell(X,Y,10,2.5,'rgba(0,0,0,.3)');lc.save();lc.translate(X,Y);if(q.fl)lc.scale(-1,1);if(q.dim)lc.filter='brightness('+(1-q.dim*.35)+')';lc.drawImage(KN36I,f[0],f[1],f[2],f[3],Math.round(-f[4]*s),Math.round(-f[5]*s),f[2]*s,f[3]*s);lc.restore();return true}
/* 왕성 전리품 (HAN 승인): 군대를 다 이기면 보물상자 · 문지기 = 가진 스킬 +1 · 봉인 기둥 셋은 부술 때마다 셋 중 하나 (이번 판만, 성채 축복보다 작게) */
const CSBL={a:['공격력 +8%','⚔️'],h:['최대 체력 +10%','❤️'],s:['이동 속도 +6%','💨']};
function csBlApply(){const a=P.csBa||0,h=P.csBh||0,s=P.csBs||0;if(a){P.pa*=1+.08*a;P.ma*=1+.08*a}if(h)P.maxhp=Math.round(P.maxhp*(1+.1*h));if(s)P.spd*=1+.06*s}
function csLootArmy(){if(G.csLA)return;G.csLA=1;PK.push({k:'chest',x:P.x+16,y:P.y+4});toast('⚔️ 적의 군대를 무찔렀다!<br><small>보물상자를 얻었다</small>',2200);sfx('evo')}
function csLootGk(){const u=csUpOne();if(u)setTimeout(()=>toast('⬆ 문지기의 전리품: '+u,2000),1400)}
function csPyLoot(){G.csPyQ=(G.csPyQ||0)+1;setTimeout(csPyPick,600)}
function csPyPick(){if(!G||G.over||!G.csPyQ||document.getElementById('csPick'))return;if(G.csCin||G.fbOpen||G.lvOpen){setTimeout(csPyPick,500);return}G.csPyQ--;G.fbOpen=1;G.paused=true;
 const el=document.createElement('div');el.id='csPick';el.style.cssText='position:fixed;left:0;right:0;bottom:14%;z-index:60;display:flex;flex-direction:column;align-items:center;gap:6px;font-family:inherit;color:#eadcff;pointer-events:auto';
 el.innerHTML='<div style="font-size:14px;font-weight:700;text-shadow:0 1px 3px #000">봉인 기둥의 힘 · 하나를 고른다</div><div style="display:flex;gap:6px">'+Object.entries(CSBL).map(([k,v])=>`<button data-k="${k}" style="min-width:96px;padding:10px 8px;border-radius:10px;border:1px solid #9a7ad0;background:rgba(28,16,44,.92);color:#eadcff;font-size:13px">${v[1]}<br>${v[0]}</button>`).join('')+'</div>';
 el.onclick=ev=>{const b=ev.target&&ev.target.closest&&ev.target.closest('button'),k=b&&b.dataset.k;if(!k)return;el.remove();G.fbOpen=0;G.paused=false;const K={a:'csBa',h:'csBh',s:'csBs'}[k],m0=P.maxhp;P[K]=(P[K]||0)+1;recalc();if(P.maxhp>m0)P.hp=Math.min(P.maxhp,P.hp+(P.maxhp-m0));sfx('pick');toast(`${CSBL[k][1]} ${CSBL[k][0]}<br><small>이번 판 동안</small>`,1600);rlEv('기둥의 힘: '+CSBL[k][0]);if(G.csPyQ)setTimeout(csPyPick,400)};
 document.body.appendChild(el)}
/* 안뜰 기둥: 수호자(정예)와 기둥을 보라 빛줄기로 이음 · 수호자가 죽으면 그 줄이 끊김 */
function csPyBeams(q){const fr=Math.floor(G.t*8)%4,w=qw('pyb0');for(const e of E){if(e.dead||e.pyG!==q.i||e.spawnT>0)continue;const x0=q.x,y0=q.y-50,x1=e.x,y1=e.y-(e.h||20)*.55,dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);if(L<8)continue;const n=Math.max(1,Math.ceil(L/w));for(let i=0;i<n;i++){const t=(i+.5)/n;q36('pyb'+fr,x0+dx*t,y0+dy*t+qh('pyb0')/2,{rot:Math.atan2(dy,dx),a:.75,sx:L/n/w})}}}
/* 안뜰에 들어서면 카메라가 기둥 셋을 차례로 비춤 */
function csPyShow(){const C=CSL;if(!C||G.csPyS)return;G.csPyS=1;const rep=csRep(),P3=C.py.slice().sort((a,b)=>a.x-b.x),st=rep?.55:.85,d=P3.length*st+(rep?.6:1),keys=[[0,null,null,1]];P3.forEach((q,i)=>keys.push([.3+i*st,q.x,q.y-30,1.15]));const ev=[];
 ev.push({t:.3,stop:1,f:()=>csSub('','봉인 기둥 셋을 부수면 왕좌의 방이 열린다')});ev.push({t:d-.25,f:()=>csSub()});
 csScene({k:'pyshow',d,ev,cam:{bk:d-.45,keys}})}
/* 왕좌의 방 문이 열림: 카메라가 문을 비춤 → 들어갈 때까지 화살표 */
function csDoorScene(){const C=CSL;const rep=csRep(),d=rep?1.6:2.4,ev=[];ev.push({t:.5,f:()=>{if(!snd('throne_door',.8))snd('skLand',.8);addShake(2,.3)}});ev.push({t:.6,f:()=>csSub('','왕좌의 방 문이 열렸다')});ev.push({t:d-.2,f:()=>csSub()});
 csScene({k:'door',d,ev,cam:{bk:d-.5,keys:[[0,null,null,1],[.5,C.gx,C.yT+30,1.05]]}})}
/* 보스를 내 스킬 이펙트 위에 한 번 더 그림 (v12.36.1) */
function bossTop(){if(!G||state!=='play')return;for(const e of E){if(e.dead||!e.d||!e.d.boss||e.spawnT>0||e.csHide||e.csDraw||e.bur)continue;if(!onScreen(e.x,e.y,40))continue;try{lc.save();drawMon(e,0)}catch(_){}finally{lc.restore()}}}
/* 사신의 돌격 연타 (v12.36.1, 데스나이트만 2타 이상) */
function lgSeq(l){return l<2?['pierce','slam']:l<4?['pierce','back','slam']:['pierce','back','spin','slam']}
function lgStart(l,dk){const g=P.lng;P.inv=Math.max(P.inv||0,(g?g.d:.2)+.05);if(!dk){P.lgc=null;if(g)g.spin=0;return}const seq=lgSeq(l);if(g)g.spin=!seq.includes('spin');P.lgc={seq,i:1,until:G.t+1.4,cd0:P[CHG.lunge.cd]||0,dmg:g?g.dmg:skBase()*SKV.lunge.m[l]*1.2}}
function lgAim(){if(JOY.active&&Math.hypot(JOY.dx,JOY.dy)>.25)return Math.atan2(JOY.dy,JOY.dx);const t=lungeTarget(140);if(t)return Math.atan2(t.y-P.y,t.x-P.x);return P.f<0?Math.PI:0}
function lgNext(){const c=P.lgc;if(!c||c.i>=c.seq.length)return;snd('dash_slash',.3,90);const k=c.seq[c.i++],a=lgAim();c.until=G.t+1.4;if(Math.abs(Math.cos(a))>.2)P.f=Math.cos(a)<0?-1:1;
 if(k==='slam'){P.lgc=null;P.jmpA=a;P.jmpD=c.dmg;P.jmpW=G.t+1;jumpSlam();return}
 if(k==='spin'){P.spS=G.t;SPR.push({t:0});P.inv=Math.max(P.inv||0,.3);const RS=42*P.area;for(const e of E){if(e.dead||e.air||e.bur||e.spawnT>0)continue;if(Math.hypot(e.x-P.x,(e.y-P.y)*1.3)<RS+e.r){(SRC='lunge',hitE)(e,c.dmg*.65*bfac(e),P.x,P.y,110);if(e.dead)lungeKill(e)}}spinSnd();addShake(2,.12);return}
 if(k==='back'){const V=SKV.lunge,l=P.subs.lunge-1,D=V.L[l]*1.15,q={x:P.x+Math.cos(a)*D,y:P.y+Math.sin(a)*D*.8};for(let i=0;i<4;i++)obstPush(q,6);P.lng={t:0,d:.18,x0:P.x,y0:P.y,x1:q.x,y1:q.y,a,hit:new Set(),dmg:c.dmg*.42,kd:V.kd[l]*.6,cg:0,lv5:false,tt:0,dk:true,spin:0};P.inv=Math.max(P.inv||0,.25);addShake(1.4,.1);sfx('slash')}}
function lgTick(){const c=P.lgc;if(!c)return;if((G.t>c.until||!(P.dkT>0)||P.dead)&&!P.lng&&!P.jmp){const rm=c.seq.length-c.i;if(rm>0){const k=CHG.lunge.cd;P[k]=Math.max(0,(P[k]||0)-c.cd0*rm/c.seq.length)}P.lgc=null;try{updSkillBtns()}catch(_){}}}
/* 사신의 낫 (v12.36.1) · 그림 HAN skill_scythe.png: 윗줄 한 칸(던질 때)·둘째 줄 한 칸(부를 때)을 고르게 돌려 씀 */
const SC36=__SC36__,SC36I=new Image();SC36I.src='assets/sc36.webp?v=sc1';let SCY=null;
function scyDraw(k,x,y,o){const q=SC36[k];if(!q||!SC36I.complete||!SC36I.naturalWidth)return;o=o||{};const s=(o.s||1)/3;lc.save();if(o.a!=null)lc.globalAlpha=o.a;if(o.add)lc.globalCompositeOperation='lighter';lc.translate(LX(x),LY(y));if(o.rot)lc.rotate(o.rot);if(o.fl)lc.scale(-1,1);lc.drawImage(SC36I,q[0],q[1],q[2],q[3],-q[2]*s/2,-q[3]*s/2,q[2]*s,q[3]*s);lc.restore()}
function useScy(cg,aim){const V=SKV.scythe,l=P.subs.scythe-1;P.s11cd=V.cd[l]*P.bcdm;let a=aim;if(a==null){const t=lungeTarget(V.L[l]*1.1);a=t?Math.atan2(t.y-P.y,t.x-P.x):P.moving?Math.atan2(P.ay,P.ax):(P.f<0?Math.PI:0)}if(Math.abs(Math.cos(a))>.15)P.f=Math.cos(a)<0?-1:1;
 const D=V.L[l]*P.area,x1=P.x+Math.cos(a)*D,y1=P.y-6+Math.sin(a)*D*.8;SCY={st:'out',t:0,x:P.x,y:P.y-6,x0:P.x,y0:P.y-6,x1,y1,a,l,d:skBase()*V.m[l],hit:new Set(),tk:0,rot:0,dk:P.dkT>0};snd('swing',.8);snd('skDash',.4)}
function scyHit(e,dm,kb,cur,fx){(SRC='scythe',hitE)(e,dm*bfac(e),SCY.x,SCY.y,kb);if(cur&&!e.dead)crsAdd(e,1);if(fx)FX.push({k:'scy',f:fx,x:e.x,y:e.y-(e.h||16)*.5,t:0,life:.25,r:Math.random()*6.28})}
function scyRecall(pressed){const c=SCY;if(!c||c.st==='back')return;c.st='back';c.t=0;c.bx=c.x;c.by=c.y;c.hit=new Set();c.pr=!!pressed;if(pressed){snd('terror',.4);addShake(1.5,.12)}else snd('swing',.5)}
function scyUpd(dt){const c=SCY;if(!c)return;if(P.dead||state!=='play'){SCY=null;return}c.t+=dt;c.rot+=dt*(c.st==='back'&&c.pr?26:18);const R=16*P.area;
 if(c.st==='out'){const k=Math.min(1,c.t/.32),e0=1-(1-k)*(1-k);c.x=c.x0+(c.x1-c.x0)*e0;c.y=c.y0+(c.y1-c.y0)*e0;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||c.hit.has(e))continue;if(Math.hypot(e.x-c.x,(e.y-c.y)*1.2)<R+e.r){c.hit.add(e);scyHit(e,c.d*.55,40,1,'fxS')}}if(k>=1){c.st='spin';c.t=0}}
 else if(c.st==='spin'){c.tk-=dt;if(c.tk<=0){c.tk=.25;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;if(Math.hypot(e.x-c.x,(e.y-c.y)*1.2)<R*1.35+e.r)scyHit(e,c.d*.12,12,0,Math.random()<.4?'fxS':null)}}if(c.t>=3)scyRecall(0)}
 else{const k=Math.min(1,c.t/(c.pr?.26:.4)),e0=k*k,tx=P.x,ty=P.y-6;c.x=c.bx+(tx-c.bx)*e0;c.y=c.by+(ty-c.by)*e0;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||c.hit.has(e))continue;if(Math.hypot(e.x-c.x,(e.y-c.y)*1.2)<R*1.15+e.r){c.hit.add(e);const cx=(e.cxT>G.t?e.cx||0:0);scyHit(e,c.d*(c.pr?.5*(1+.35*cx):.3),c.pr?60:30,0,c.pr&&cx>0?'fxC':'fxS')}}
  if(k>=1){SCY=null;P.scyB=G.t+4;snd('scythe_catch',.55,150);FX.push({k:'scy',f:'fxF',x:P.x,y:P.y-8,t:0,life:.3,r:0,s:.8});snd('k_spark',.6)}}}
function scySweep(tg){if(!(P.scyB>G.t)){P.scyB=0;return}P.scyB=0;const V=SKV.scythe,l=(P.subs.scythe||1)-1,dm=skBase()*V.m[l]*.6,R=40*P.area,fa=tg?Math.atan2(tg.y-P.y,tg.x-P.x):(P.f<0?Math.PI:0);
 for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;const dx=e.x-P.x,dy=e.y-P.y;if(Math.hypot(dx,dy*1.2)<R+e.r&&Math.abs(angDiff(Math.atan2(dy,dx),fa))<1.6)(SRC='scythe',hitE)(e,dm*bfac(e),P.x,P.y,90)}
 FX.push({k:'scy',f:'fxX',x:P.x+Math.cos(fa)*16,y:P.y-6+Math.sin(fa)*12,t:0,life:.3,r:0,s:1.25});addShake(2,.12);sfx('slash')}
function drawScy(){const c=SCY;if(c)scyDraw(c.st==='back'&&c.pr||c.dk?'scR':'scT',c.x,c.y,{rot:c.rot,s:.95});for(const f of FX){if(f.k!=='scy')continue;const k=f.t/f.life;scyDraw(f.f,f.x,f.y,{rot:f.r,a:1-k,add:1,s:(f.s||.6)*(1+.2*k)})}}

const BB36=__BB36__;

/* 소리 (v12.36.1, HAN): 공성전 음악 + 효과음. assets/snd/ 에 파일이 없으면 조용히 넘어감 (파일만 갈아 끼우면 됨) */
const SND36=['horn','army_charge','barrier_crack','barrier_shatter','ram_hit','gate_burst','chain_snap','pillar_break','throne_door','scythe_spin','scythe_catch','maw_bite','maw_gulp','dash_slash','bolt_big','bug_roar','bug_slam','dk_transform'];
SND36.push('blood_splat','bone_break','metal_clink','player_hurt','dash_roll','bow_shot','magic_shot','summon','levelup','card_pick','coin','boss_appear','revive','fire_burst','ice_crack','bone_spear','bone_wall','fog','pull','potion','impact_a','impact_b','impact_c');SNDF.impact=['impact_a','impact_b','impact_c'];SNDF.xpg=['coin'];
for(const n of SND36){if(!/^impact_/.test(n))SNDF[n]=[n];try{fetch('assets/snd/'+n+'.mp3?v='+(AVH['snd/'+n]||AV0)).then(r=>r.ok?r.arrayBuffer():null).then(b=>{if(b)SNDR[n]=b}).catch(()=>{})}catch(e){}}
setTimeout(()=>Object.assign(TRK,{siege:{f:'mus_siege',v:.5},throne:{f:'mus_throne',v:.5},king:{f:'mus_king',v:.52},drums:{f:'march_drums',v:.6},wind:{f:'wind_hall',v:.5}}),0);
function csMusLoad(){for(const k of ['drums','siege','throne','king','wind'])trkLoad(k)}
/* 뿔피리 뒤 성문까지 걷기~일기토: 북소리만 · 1진 돌격~성문~안뜰: 공성 · 왕좌의 방(왕이 앉아 있음): 왕좌 · 왕이 일어섬: 왕 · 왕이 쓰러진 뒤: 바람 소리만 */
function csMus(){if(!G||!G.cast)return undefined;if(G.csKD)return 'wind';if(G.cs>=5){const b=G.boss;return b&&!b.dead?(b.seat?'throne':'king'):'wind'}if(G.csW||(G.cs===1&&G.csDuel!==2))return 'drums';if(G.cs>=1)return 'siege';return undefined}
const SNDLP={};function sndLoop(k,on,g){const L=SNDLP[k];if(on&&sndMuted('s:'+k))on=false;if(on){if(L||!SAVE.sfx||!actx())return;sndDecode();const b=SNDB[(SNDF[k]||[])[0]];if(!b)return;const a=AU.ctx,src=a.createBufferSource(),gn=a.createGain();src.buffer=b;src.loop=true;gn.gain.value=g*sfxV();src.connect(gn);gn.connect(AU.m);src.start();SNDLP[k]={src,gn,g}}else if(L){try{L.gn.gain.setTargetAtTime(0,AU.ctx.currentTime,.05);L.src.stop(AU.ctx.currentTime+.2)}catch(e){}SNDLP[k]=null}}
setInterval(()=>{const on=!!(typeof SCY!=='undefined'&&SCY&&SCY.st!=='out'&&G&&!G.paused&&state==='play');sndLoop('scythe_spin',on,.28);const L=SNDLP.scythe_spin;if(L&&AU.ctx)try{L.gn.gain.setTargetAtTime(L.g*sfxV(),AU.ctx.currentTime,.1)}catch(e){}},150);

var SFXSND={boom:['impact',.32],k_spark:['metal_clink',.2],k_bone:['bone_break',.25],k_blood:['blood_splat',.22],k_goo:['blood_splat',.22],k_dust:[null],hurt:['player_hurt',.45],dash:['dash_roll',.35],bow:['bow_shot',.25],shot:['magic_shot',.25],summon:['summon',.4],lv:['levelup',.5],pick:['card_pick',.3],coin:['coin',.25],xpg:['xpg',.12],boss:['boss_appear',.55],revive:['revive',.55],angel:['revive',.55]};

/* 소리 고르기 (HAN 15:02): 끄고 싶은 소리만 끄기 · 묶음 6개 · 물약은 처음부터 꺼짐 */
const SNDG=[['atk','내 공격'],['skill','스킬'],['sum','소환수'],['mob','몬스터'],['boss','보스와 연출'],['menu','메뉴']];
const SNDI=[
 ['swing','atk','칼 휘두르기','s:swing x:slash'],['hit','atk','베기 적중','s:hit s:dkh x:hit'],['crit','atk','치명타','s:crit x:crit'],['impact','atk','쿵 충격','s:impact x:boom'],['dash','atk','구르기','s:dash_roll x:dash'],
 ['lunge','skill','사신의 돌격','s:skLunge s:dash_slash'],['mawb','skill','아가리 한 입','s:maw_bite'],['mawg','skill','아가리 삼키기','s:maw_gulp'],['scys','skill','낫 회전','s:scythe_spin'],['scyc','skill','낫 받기','s:scythe_catch'],
 ['fire','skill','불길','s:fire_burst'],['ice','skill','얼음','s:ice_crack s:skDash'],['spear','skill','뼈창','s:bone_spear s:skSpear'],['bwall','skill','뼈 벽','s:bone_wall'],['fog','skill','죽음의 안개','s:fog'],['pull','skill','끌어당기기','s:pull'],
 ['bolt','skill','낙뢰','s:bolt_big s:skThunder'],['roar','skill','죽음의 포효','s:skRoar'],['land','skill','땅울림','s:skLand'],['grasp','skill','움켜쥐기','s:skGrasp'],['corpse','skill','시체 폭발','s:skCorpse'],['skx','skill','스킬 알림 (전자음)','x:skill x:skill2'],
 ['dk','skill','데스나이트 변신','s:dk_transform s:skDk'],['potion','skill','물약','s:potion x:potion'],
 ['summon','sum','소환','s:summon x:summon'],['bugr','sum','버그베어 포효','s:bug_roar'],['bugs','sum','버그베어 내리치기','s:bug_slam'],['rattle','sum','해골 달그락','s:rattle'],
 ['blood','mob','피 튀김','s:blood_splat x:k_blood x:k_goo'],['bone','mob','뼈 부서짐','s:bone_break x:k_bone'],['metal','mob','쇠 부딪힘','s:metal_clink x:k_spark'],['bow','mob','화살','s:bow_shot x:bow'],['magic','mob','마법 탄','s:magic_shot x:shot'],
 ['hurt','mob','내가 맞음','s:player_hurt x:hurt'],['dust','mob','먼지 (전자음)','x:k_dust'],['stomp','mob','쿵쿵 (전자음)','x:stomp'],['moo','mob','소 울음 (전자음)','x:moo'],
 ['boss','boss','보스 등장','s:boss_appear s:bossA s:bossB s:bossC x:boss'],['broar','boss','보스 포효','s:roarA s:roarB s:roarC'],['horn','boss','뿔피리','s:horn'],['army','boss','군대 돌격','s:army_charge'],['ram','boss','파성추','s:ram_hit'],
 ['barrier','boss','보호막','s:barrier_crack s:barrier_shatter'],['gate','boss','성문 부서짐','s:gate_burst'],['chain','boss','사슬 끊김','s:chain_snap'],['pillar','boss','기둥 부서짐','s:pillar_break'],['door','boss','왕좌의 방 문','s:throne_door'],
 ['terror','boss','공포 (전자음)','x:terror'],['heart','boss','심장 소리 (전자음)','x:heart'],
 ['lv','menu','레벨업','s:levelup x:lv'],['card','menu','카드 고르기','s:card_pick x:pick'],['coin','menu','동전','s:coin x:coin'],['xp','menu','경험치 줍기','s:xpg x:xpg'],['evo','menu','보상 알림 (전자음)','x:evo'],['revive','menu','부활','s:revive x:revive x:angel'],['bell','menu','종 (전자음)','x:bell']];
const SNDMAP={};for(const it of SNDI)for(const k of it[3].split(' '))SNDMAP[k]=it[0];
const SNDDEF={potion:1};
function sndOffO(){if(!SAVE.sndOff)SAVE.sndOff=Object.assign({},SNDDEF);return SAVE.sndOff}
let SNDPV=0;function sndMuted(k){if(SNDPV)return false;const id=SNDMAP[k];return !!(id&&sndOffO()[id])}
function sndOffList(){const o=sndOffO();const L=SNDI.filter(it=>o[it[0]]).map(it=>it[2]);return L.length?L.join(', '):'없음'}
function sndPot(){if(sndMuted('s:potion'))return;if(!snd('potion',.4)){SNDPV=1;try{sfx('pick')}finally{SNDPV=0}}}
function sndPrev(it){actx();sndDecode();SNDPV=1;try{for(const k of it[3].split(' ')){const [t,n]=k.split(':');if(t==='s'&&SNDF[n]&&playS(n,1,.6))return;if(t==='x'&&n!=='potion'){sfx(n);return}}}finally{SNDPV=0}}
function sndMenu(){let w=$('sndSel');if(w)w.remove();w=document.createElement('div');w.id='sndSel';w.style.cssText='position:fixed;inset:0;z-index:1300;background:rgba(8,6,12,.92);overflow-y:auto;-webkit-overflow-scrolling:touch;padding:14px 12px 30px;color:#e8e0f0;font-size:15px';
 const open=sndMenu.open||(sndMenu.open={});
 const draw=()=>{const o=sndOffO();let h='<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px"><b style="font-size:18px">🔈 소리 고르기</b><button data-x="close" style="flex:none;width:auto;min-width:74px;min-height:40px;border-radius:8px;border:1px solid #6a5a80;background:#2a2238;color:#fff;font-size:15px">닫기</button></div>';
  for(const [g,gn] of SNDG){const L=SNDI.filter(it=>it[1]===g),on=L.filter(it=>!o[it[0]]).length;
   h+=`<div style="border:1px solid #4a3a60;border-radius:10px;margin:8px 0;background:#1c1622"><div style="display:flex;align-items:center;gap:8px;padding:6px 8px"><button data-g="${g}" style="flex:1;text-align:left;background:none;border:0;color:#e8e0f0;font-size:16px;padding:10px 4px">${open[g]?'▼':'▶'} <b>${gn}</b> <small style="color:#a898c0">${on}/${L.length} 켜짐</small></button><button data-gt="${g}" style="min-width:74px;min-height:40px;border-radius:8px;border:1px solid #6a5a80;background:${on?'#3a2a50':'#222'};color:#fff;font-size:15px">${on?'켜짐':'꺼짐'}</button></div>`;
   if(open[g])for(const it of L){const off=!!o[it[0]];h+=`<div style="display:flex;align-items:center;gap:6px;padding:4px 8px 4px 22px;border-top:1px solid #2e2440"><span style="flex:1;color:${off?'#7a7088':'#e8e0f0'}">${it[2]}</span><button data-p="${it[0]}" style="min-width:48px;min-height:40px;border-radius:8px;border:1px solid #6a5a80;background:#2a2238;color:#fff;font-size:15px">▶</button><button data-t="${it[0]}" style="min-width:74px;min-height:40px;border-radius:8px;border:1px solid #6a5a80;background:${off?'#222':'#3a2a50'};color:#fff;font-size:15px">${off?'꺼짐':'켜짐'}</button></div>`}
   h+='</div>'}
  h+='<button data-x="reset" class="btn gray" style="width:100%;margin-top:12px;font-size:15px;padding:12px">전부 처음대로</button><div style="color:#8a80a0;font-size:12px;margin-top:6px;text-align:center">물약 소리는 처음부터 꺼져 있어요</div>';
  w.innerHTML=h};
 w.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;const o=sndOffO(),d=b.dataset;
  if(d.x==='close'){w.remove();return}if(d.x==='reset'){SAVE.sndOff=Object.assign({},SNDDEF);save();draw();return}
  if(d.g){open[d.g]=!open[d.g];draw();return}
  if(d.gt){const L=SNDI.filter(it=>it[1]===d.gt),on=L.some(it=>!o[it[0]]);for(const it of L){if(on)o[it[0]]=1;else delete o[it[0]]}save();draw();return}
  if(d.t){if(o[d.t])delete o[d.t];else o[d.t]=1;save();draw();return}
  if(d.p){const it=SNDI.find(x=>x[0]===d.p);if(it)sndPrev(it)}};
 draw();document.body.appendChild(w)}
