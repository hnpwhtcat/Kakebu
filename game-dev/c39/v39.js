/* v12.39 (HAN 01-01 18:39 "아무 특징없는 잡몹은 최소한으로… 한마리한마리 특징이 있게, 어느정도 강하게", 18:43 "너무 맵이 어지러워지는건원치않으니 투명하게") */
/* ---- 몹 구성: 특징 없는 잡몹은 30%, 나머지는 특징 몹 (체력 1.6 · 공격 1.25 · 경험치·골드·진행 1.6) ---- */
const PLAIN39={babySpider:1,rat:1,bat:1,farmer:1,kobold:1,goblin:1,beetle:1,cspider:1,ghoul:1,gknight:1,gnasher:1,fsoldier:1};
function wpick39(L){const P0=L.filter(a=>ED[a[0]]&&PLAIN39[a[0]]),T0=L.filter(a=>ED[a[0]]&&!PLAIN39[a[0]]);return wpickE(Math.random()<.3?(P0.length?P0:T0):(T0.length?T0:P0))}
function tr39(e){if(!e||PLAIN39[e.type]||e.d.elite||e.elite||e.d.boss||e.d.minion||e.minion||e.tr39)return;e.tr39=1;e.hp*=1.6;e.max=e.hp;e.dmg*=1.25;e.xpm=(e.xpm||1)*1.6;e.mg=(e.mg||1)*1.6}
/* 큰 공격 예고: 일반 몹·정예의 예고는 한 번에 2개까지 */
function big39(){let n=0;for(const w of WARN){const o=w.own||w.ow2;if(o&&!o.dead&&o.d&&!o.d.boss&&w.t<w.life)n++}return n}
function wGate39(){const o=LACT&&LACT.t===G.t?LACT.e:null;if(!o||!o.d||o.d.boss||o.d.duel||o.d.hero||o.d.elite||o.elite||o.st)return true;if(big39()<2)return true;o.act=null;o.cd=Math.max(o.cd||0,.7);o.cd2=Math.max(o.cd2||0,.7);return false}
/* ---- 새 패턴 몹 (기존 그림) ---- */
function ed39(id,src,o){ED[id]=Object.assign({},ED[src],{id},o);delete ED[id].grp;HVNO[o.beh]=1}
ed39('pOrc','orc',{name:'돌격 오크',beh:'pOrc'});
ed39('pShaman','gShaman',{name:'치유 주술사',beh:'pShaman'});
ed39('pWraith','wraith',{name:'그림자 레이스',beh:'pWraith'});
ed39('pVol','orcar',{name:'일제 사격 궁수',beh:'pVol'});
ed39('pTwin','mDig',{name:'쌍둥이 해골',beh:'pTwin',minion:0,undead:0,ms:null,xp:3,hp:60});
ed39('pShield','mIce',{name:'서리 수호 정령',beh:'pShield',minion:0,ms:null,xp:4,hp:60});
Object.assign(MDESC,{pOrc:["초원","붉은 띠를 그린 뒤 곧게 돌진한다 · 벽이나 뼈 벽에 부딪히면 2초 기절","멈출 줄 모르는 오크."],pShaman:["초원","뒤에서 주문을 외워 다친 몹을 치유한다 · 외우는 동안 한 대 맞으면 끊긴다","무리의 목숨줄을 쥔 주술사."],pWraith:["묘지","벽을 지나 사라졌다가 등 뒤에서 나타나 벤다 (바닥 예고)","그림자 속에서만 숨을 쉰다."],pVol:["얼음 성채","셋이 나란히 서서 한꺼번에 쏜다 (줄 예고) · 하나를 잡으면 틈이 생긴다","얼어붙은 성벽의 궁수대."],pTwin:["묘지","하나만 쓰러뜨리면 3초 뒤 다시 일어난다 · 둘 다 3초 안에","같은 날 묻힌 두 해골."],pShield:["얼음 성채","곁의 몹에게 서리 보호막 (3대, 화염 폭발은 한 번에)","얼음 속의 수호령."]});
function aiN6(e,D,dt,d,dx,dy,ux,uy,sp,V){let vx=V[0],vy=V[1];if(e.nem)nemAI(e);
 switch(D.beh){
  case 'pOrc':{e.cd=(e.cd==null?rand(1,2):e.cd)-dt;
   if(e.st==='wind'){vx=vy=0;e.stt-=dt;e.f=Math.cos(e.ba)<0?-1:1;if(e.stt<=0){e.st='run';e.stt=.8;e.hitDone=false;e.lx=e.x;e.ly=e.y;e.blk=0}return[0,0]}
   if(e.st==='run'){e.stt-=dt;const v=240;vx=Math.cos(e.ba)*v;vy=Math.sin(e.ba)*v;e.run=1;e.f=vx<0?-1:1;
    const mv=Math.hypot(e.x-e.lx,e.y-e.ly);e.blk=e.stt<.74&&mv<v*dt*.35?(e.blk||0)+1:0;e.lx=e.x;e.ly=e.y;
    if(!e.hitDone&&d<eR(e)+10){e.hitDone=true;hurtP(e.dmg*1.4,false,e);knockP(e.x,e.y,200)}
    if(e.blk>=2||obstHit(e.x+Math.cos(e.ba)*10,e.y+Math.sin(e.ba)*10)||BW.some(w=>w.t<w.life&&Math.abs((e.x-w.x)*w.px+(e.y-w.y)*w.py)<w.L/2+e.r&&Math.abs((e.x-w.x)*w.nx+(e.y-w.y)*w.ny)<e.r*.6+9)){e.st=0;e.run=0;e.stunT=Math.max(e.stunT||0,2);e.cd=rand(2.5,3.5);G.orcSt=(G.orcSt||0)+1;TX.push({x:e.x,y:e.y-e.h-6,v:'기절!',t:0,col:'#ffe08a'});addShake(1.5,.1);sfx('k_bone');return[0,0]}
    if(e.stt<=0){e.st=0;e.run=0;e.cd=rand(3,4.5)}return[vx,vy]}
   e.run=0;if(e.cd<=0&&d<150&&d>45&&big39()<2){e.st='wind';e.stt=.9;e.ba=Math.atan2(dy,dx);warnL(e.x,e.y,e.ba,Math.min(200,d+60),9,.9,'#ff3030');const w=WARN[WARN.length-1];if(w)w.own=e;sfx('k_spark');return[0,0]}
   return null}
  case 'pShaman':{const keep=110;e.run=false;
   if(e.chant){e.chT-=dt;e.act='atk';e.at=((e.at||0)+dt)%.6;e.ad=.6;e.hitDone=true;
    if(e.chT<=0){e.chant=0;e.act=null;let n=0;for(const o of E){if(o.dead||o===e||o.d.boss||Math.hypot(o.x-e.x,o.y-e.y)>90||o.hp>=o.max)continue;const h=o.max*.35;o.hp=Math.min(o.max,o.hp+h);num(o.x,o.y-o.h,Math.round(h),'#6dff8a');n++}if(n){TX.push({x:e.x,y:e.y-e.h-6,v:'치유!',t:0,col:'#8fff9a'});G.shHeal=(G.shHeal||0)+1}e.cd=rand(5,6.5)}return[0,0]}
   if(d<keep-15){vx=-ux*sp*1.1;vy=-uy*sp*1.1;e.run=true}else if(d<keep+25){vx=-uy*sp*.5;vy=ux*sp*.5}
   e.cd=(e.cd==null?2.5:e.cd)-dt;
   if(e.cd<=0&&d<220){if(E.some(o=>!o.dead&&o!==e&&!o.d.boss&&o.hp<o.max*.85&&Math.hypot(o.x-e.x,o.y-e.y)<90)){e.chant=1;e.chT=1.6;e.at=0;TX.push({x:e.x,y:e.y-e.h-6,v:'치유 주문…',t:0,col:'#8fff9a'});sfx('k_spark')}else e.cd=1}
   e.f=(e.run?vx:dx)<0?-1:1;return[vx,vy]}
  case 'pWraith':{e.cd=(e.cd==null?rand(2,3):e.cd)-dt;
   if(e.st==='fade'){e.hide=1;const bx=P.x-(P.f||1)*34,by=P.y+4,ddx=bx-e.x,ddy=by-e.y,dd=Math.hypot(ddx,ddy)||1,v=sp*2.6;e.stt-=dt;e.f=ddx<0?-1:1;
    if((dd<12||e.stt<=0)&&big39()<2){e.st='warn';e.stt=.9;e.wx=P.x;e.wy=P.y;warnC(e.wx,e.wy,22,.9,'#ff3030');const w=WARN[WARN.length-1];if(w)w.own=e;return[0,0]}return[ddx/dd*v,ddy/dd*v]}
   if(e.st==='warn'){e.stt-=dt;e.hide=e.stt>.35?1:0;e.f=e.wx<e.x?-1:1;if(e.stt<=0){e.st='show';e.stt=2.2;e.act='atk';e.at=0;e.ad=.5;e.hitDone=true;if(Math.hypot(P.x-e.wx,P.y-e.wy)<22+3&&!(P.dashT>0)){hurtP(e.dmg*1.3,false,e);G.wrHit=(G.wrHit||0)+1}else G.wrMiss=(G.wrMiss||0)+1;sfx('slash')}return[0,0]}
   if(e.st==='show'){e.hide=0;e.stt-=dt;if(e.act){e.at+=dt;if(e.at>=e.ad)e.act=null}if(e.stt<=0){e.st=0;e.cd=rand(1.5,2.5)}return[vx*.3,vy*.3]}
   e.hide=0;if(e.cd<=0&&d<260){e.st='fade';e.stt=2.6}return[vx*.8,vy*.8]}
  case 'pVol':{if(e.vFire&&G.t>=e.vFire){e.vFire=0;eShoot(e,'aproj',e.va,300,e.dmg*1.2,3,.9,{ap:'orcar',nf:2});sfx('slash')}const g=e.vg;if(!g)return null;const L=g.m.filter(o=>!o.dead);const i=g.m.indexOf(e),a=g.a,tx=P.x+Math.cos(a)*140-Math.sin(a)*(i-1)*28,ty=P.y+(Math.sin(a)*140+Math.cos(a)*(i-1)*28)*.8;
   if(g.vT>G.t){e.f=Math.cos(e.va)<0?-1:1;return[0,0]}
   if(g.vF&&g.vF<=G.t){g.vF=0}
   const ddx=tx-e.x,ddy=ty-e.y,dd=Math.hypot(ddx,ddy);if(dd>6){vx=ddx/dd*sp*1.1;vy=ddy/dd*sp*1.1}else vx=vy=0;e.f=dx<0?-1:1;
   if(L[0]===e){g.cd=(g.cd==null?2:g.cd)-dt;g.a+=dt*.15;
    if(g.cd<=0&&L.every(o=>Math.hypot(o.x-P.x,o.y-P.y)<230)&&big39()<2){g.cd=rand(5,6.5);g.vT=G.t+1.05;G.volN=(G.volN||0)+1;
     for(const o of L){o.va=Math.atan2(P.y-o.y,P.x-o.x);warnL(o.x,o.y,o.va,250,7,1.05,'#ff3030');const w=WARN[WARN.length-1];if(w)w.own=o;o.act='atk';o.at=0;o.ad=1.2;o.hitAt=1.05;o.hitDone=false;o.vFire=G.t+1.05}}}
   return[vx,vy]}
  case 'pTwin':{const o=e.tw;if(o&&o.dead&&!o.twR){if(o.twD==null){o.twD=G.t;TX.push({x:e.x,y:e.y-e.h-8,v:'3초 안에 둘 다!',t:0,col:'#9fd8ff'})}if(G.t-o.twD>=3){o.twR=1;const n=spawnE('pTwin',o.x,o.y);if(n){n.spawnT=.6;n.noxp=1;n.p39=1;n.tw=e;e.tw=n;n.tintC=e.tintC;n.hp=n.max=e.max;G.twRev=(G.twRev||0)+1;TX.push({x:n.x,y:n.y-n.h-6,v:'되살아났다!',t:0,col:'#9fd8ff'})}}}
   e.cd=(e.cd==null?rand(.5,1.2):e.cd)-dt;
   if(e.act){e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;if(d<eR(e)+12)hurtP(e.dmg,false,e);sfx('slash')}if(e.at>=e.ad)e.act=null;return[vx*.2,vy*.2]}
   if(e.cd<=0&&d<eR(e)+8){e.act='atk';e.at=0;e.ad=.6;e.hitAt=.35;e.hitDone=false;e.cd=rand(1.2,1.8)}return null}
  case 'pShield':{let t=e.prt;if(!t||t.dead){t=null;let bd=150;for(const o of E){if(o.dead||o===e||o.d.boss||o.type==='pShield'||o.spawnT>0)continue;const q=Math.hypot(o.x-e.x,o.y-e.y);if(q<bd){bd=q;t=o}}e.prt=t}
   e.cd=(e.cd==null?1.2:e.cd)-dt;
   if(t){const tx=t.x+(P.x<t.x?1:-1)*20,ty=t.y-8,ddx=tx-e.x,ddy=ty-e.y,dd=Math.hypot(ddx,ddy)||1;vx=dd>6?ddx/dd*sp*1.3:0;vy=dd>6?ddy/dd*sp*1.3:0;
    if(e.cd<=0&&!(t.fsH>0&&t.shU>G.t)&&Math.hypot(t.x-e.x,t.y-e.y)<60){t.fsH=3;t.shU=G.t+9;e.cd=7;G.fsN=(G.fsN||0)+1;FX.push({k:'f9',n:'icX',x:t.x,y:t.y+2,s:.45,t:0,life:.35,a:.6});TX.push({x:t.x,y:t.y-t.h-6,v:'서리 보호막',t:0,col:'#9fe0ff'})}}
   else if(d<90){vx=-ux*sp;vy=-uy*sp}
   e.f=(t?t.x:P.x)<e.x?-1:1;return[vx,vy]}
 }
 return null}
/* 서리 보호막: 3대 맞으면 깨짐 (한 번에 여러 번 맞아도 0.15초에 한 번만 셈), 화염 폭발은 한 번에 */
const FSNO={burn:1,poison:1,bleed:1};
function fs39(e){if(!(e.shU>G.t)){e.fsH=0;return}if(SRC==='frost'&&G.map==='ice')e.fsH=0;else if(!FSNO[SRC]&&G.dmgSrc!=='burn'&&!(e.fsHT>G.t)){e.fsHT=G.t+.15;e.fsH--}if(e.fsH<=0){e.fsH=0;e.shU=0;FX.push({k:'f9',n:'frS',x:e.x,y:e.y-(e.h||16)*.4,s:.6,t:0,life:.3,a:.8});TX.push({x:e.x,y:e.y-e.h-6,v:'깨짐!',t:0,col:'#9fe0ff'})}}
function chInt39(e){if(e.dead)return;e.chant=0;e.act=null;e.cd=3;G.shInt=(G.shInt||0)+1;TX.push({x:e.x,y:e.y-e.h-6,v:'끊김!',t:0,col:'#ffe08a'})}
/* 패턴 몹 나오기: 한 번에 한 가지, 30초쯤마다 */
function p39Mk(k,x,y){const e=spawnE(k,x,y);if(e){e.og='i';e.p39=1;tr39(e)}return e}
function p39Spawn(){if(G.cast||CK||G.hd||DU||HPV||(G.boss&&!G.boss.dead)||G.intro||evBlocked())return;if((G.mt||0)<60)return;if(!(G.p39T>0))G.p39T=G.t+rand(10,20);if(G.t<G.p39T)return;if(E.some(e=>!e.dead&&e.p39)){G.p39T=G.t+5;return}if(nCnt()>nCap())return;G.p39T=G.t+rand(28,40);
 const L={prairie:['pOrc','pShaman'],grave:['pWraith','pTwin'],ice:['pVol','pShield']}[G.map];if(!L)return;G.p39N=(G.p39N||0)+1;const k=L[G.p39N%L.length],S=ringPos();
 if(k==='pOrc'){p39Mk('pOrc',S.x,S.y);if(Math.random()<.5)p39Mk('pOrc',S.x+20,S.y+14)}
 else if(k==='pShaman'){p39Mk('pShaman',S.x,S.y);for(let i=0;i<3;i++){const w=spawnE(i?'goblin':'orc',S.x+rand(-24,24),S.y+rand(-20,20));if(w){w.og='i';w.p39=1}}}
 else if(k==='pWraith'){p39Mk('pWraith',S.x,S.y);if(Math.random()<.5)p39Mk('pWraith',S.x+24,S.y)}
 else if(k==='pTwin'){const a=p39Mk('pTwin',S.x,S.y),b=p39Mk('pTwin',S.x+22,S.y+6);if(a&&b){a.tw=b;b.tw=a;a.tintC=b.tintC='#9fd8ff'}}
 else if(k==='pVol'){const g={m:[],a:Math.atan2(S.y-P.y,S.x-P.x),cd:2};for(let i=0;i<3;i++){const e=p39Mk('pVol',S.x+i*22,S.y+i*6);if(e){e.vg=g;g.m.push(e)}}}
 else if(k==='pShield'){p39Mk('pShield',S.x,S.y);for(let i=0;i<2;i++){const w=spawnE('fsoldier',S.x+rand(-24,24),S.y+rand(-20,20));if(w){w.og='i';w.p39=1}}}}
/* 90초쯤마다 약한 잡몹 떼 15마리 (화면 제한 밖) */
function h39(){if(G.cast||CK||G.hd||DU||HPV||(G.boss&&!G.boss.dead)||G.intro||evBlocked())return;if(!(G.h39T>0))G.h39T=G.t+90;if(G.t<G.h39T)return;G.h39T=G.t+rand(85,100);
 const L=(mapWaves()[Math.min(10,Math.floor((G.mt||0)/60))]||[]).filter(a=>PLAIN39[a[0]]&&ED[a[0]]);if(!L.length)return;const a=Math.random()*6.283,cx=P.x+Math.cos(a)*VW*.62,cy=P.y+Math.sin(a)*VH*.55;G.h39N=(G.h39N||0)+1;
 for(let i=0;i<15;i++){const e=spawnE(wpickE(L),cx+rand(-30,30),cy+rand(-24,24));if(!e)continue;e.hd39=1;e.og='i';e.hp*=.5;e.max=e.hp;e.sp*=1.25;e.xpm=(e.xpm||1)*.6;e.mg=(e.mg||1)*.6}
 toast('⚠️ 잡몹 떼가 몰려온다!',1300)}
/* 일시정지 스킬: 아이콘을 누르면 그 줄 바로 밑에 설명 · 계열·버튼/자동 표시 */
function own39(id,el){const row=el.closest('.orow');if(!row)return;const nx=row.nextElementSibling,open=nx&&nx.classList.contains('od39')&&nx.dataset.id===id;for(const o of document.querySelectorAll('.od39'))o.remove();if(open)return;
 const K=SK[id],l=Math.max(1,P.subs[id]||0),fm=FAM[id],F=fm&&FAMN[fm];let v='';try{v=skD(id,l)||''}catch(_){}
 const tag=(t,c)=>`<span style="display:inline-block;font-size:10px;padding:0 5px;margin-left:4px;border-radius:6px;border:1px solid ${c};color:${c}">${t}</span>`;
 const d=document.createElement('div');d.className='od39';d.dataset.id=id;d.style.cssText='font-size:11px;line-height:1.45;margin:2px 0 6px;padding:6px 8px;border-radius:8px;background:rgba(255,255,255,.06);text-align:left';
 d.innerHTML=`<div><b>${K.i||''} ${K.n}</b> <small>${l>=5?'MAX':'Lv'+l}</small>${F?tag(F[1],F[2]):tag('공용','#a8a0b8')}${tag(K.t==='b'?'버튼':'자동','#c8c0d8')}</div><div style="opacity:.9;margin-top:2px">${K.d||''}</div>${v?`<div style="opacity:.7;margin-top:2px">${v}</div>`:''}`;row.after(d)}
/* 공격 예고 새 그림 (art39/tg39.py → tg39.webp): 안쪽은 반투명, 테두리만 또렷 · 긴 직선은 양 끝과 가운데 문양은 그대로 두고 사이만 늘림 */
const TG39=__TG39__,TG9I=new Image();TG9I.src='assets/tg39.webp?v=tg1';
function tgD(n,X,Y,sx,sy,a,rot){const q=TG39.f[n];if(!q||!TG9I.complete||!TG9I.naturalWidth||a<=0)return;lc.save();lc.globalAlpha=Math.min(1,a);lc.translate(X,Y);if(rot)lc.rotate(rot);lc.drawImage(TG9I,q[0],q[1],q[2],q[3],-q[4]*sx,-q[5]*sy,q[2]*sx,q[3]*sy);lc.restore()}
function tgStrip(n,X,Y,len,hs,a,rot){const q=TG39.f[n],G0=TG39.g.L;if(!q||!TG9I.complete||!TG9I.naturalWidth||a<=0)return;const c=G0.cap,m0=G0.m0,m1=G0.m1,Ls=G0.L,ax=q[4],ay=q[5];
 const capW=c*hs,motW=(m1-m0)*hs,plain=len-2*capW-motW;lc.save();lc.globalAlpha=Math.min(1,a);lc.translate(X,Y);if(rot)lc.rotate(rot);
 if(plain<=0){const sx=len/Ls;lc.drawImage(TG9I,q[0],q[1],q[2],q[3],-ax*sx,-ay*hs,q[2]*sx,q[3]*hs)}
 else{const H=q[3],dy=-ay*hs,dh=H*hs,P0=m0-c,P1=Ls-c-m1,pw=plain/2,sl=(sx0,sw,dx,dw)=>{if(sw>0&&dw>0)lc.drawImage(TG9I,q[0]+ax+sx0,q[1],sw,H,dx,dy,dw,dh)};
  lc.drawImage(TG9I,q[0],q[1],ax+c,H,-ax*hs,dy,(ax+c)*hs,dh);
  sl(c,P0,capW,pw);sl(m0,m1-m0,capW+pw,motW);sl(m1,P1,capW+pw+motW,pw);
  const r0=Ls-c;lc.drawImage(TG9I,q[0]+ax+r0,q[1],q[2]-(ax+r0),H,len-capW,dy,(q[2]-(ax+r0))*hs,dh)}
 lc.restore()}
function drawWarn39(w,k,cx,cy,S){const X=RP(w.x-cx),Y=RP(w.y-cy),ap=Math.min(1,w.t/.1),fl=k>.93,fi=fl?5:Math.min(4,Math.floor(k*5)),g=TG39.g;
 if(w.k==='c'){const sx=w.r*S/g.C.rx,sy=w.r*S*.575/g.C.ry;tgD('c'+fi,X,Y,sx,sy,ap);return}
 if(w.k==='l'){tgStrip('l'+fi,X,Y,w.L*S,w.w*S/g.L.hw,ap,w.a);return}
 const s=w.L*S/g.K.L,sp=Math.min(1.3,Math.max(.2,w.sp||.75)),sy=s*Math.max(.75,Math.min(2,Math.tan(sp)/Math.tan(g.K.t)));tgD('k'+fi,X,Y,s,sy,ap,w.a)}
/* ---- E. 보스 빈틈 (HAN 18:47 "기본방어력을 좀 올려주고, 그대신 빈틈 데미지를 크게"): 보스는 평소 받는 피해 -25%.
   큰 예고 공격이 나를 못 맞히면 1.5초 빈틈 (못 움직이고 못 때림, 받는 피해 2배 = 예전의 2배). 빈틈 끝나고 8초 동안은 다시 안 생김. 끊기(무너졌다)도 2배, 서로·도끼 박힘과 안 겹침 */
function bo39(e){return !!(e&&e.d&&e.d.boss&&!e.d.duel&&!e.d.hero&&e.type!=='kking')}
function op39On(e){return e.brkT>G.t||e.op39T>G.t}
let OP39=[];
function op39Upd(){if(!G||G.over)return;for(const w of WARN){if(w.o39)continue;w.o39=1;const o=w.own||w.ow2;if(!bo39(o)||o.dead||w.life>2.2)continue;OP39.push({e:o,end:G.t+Math.max(0,w.life-w.t),t0:G.t})}
 for(const q of OP39){if(q.done||G.t<q.end+.3)continue;q.done=1;const e=q.e;if(e.dead||op39On(e)||e.op39Cd>G.t||e.stunT>0)continue;if(P.hbE===e&&P.hbT>=q.t0-.05)continue;
  e.op39T=G.t+1.5;e.op39Cd=G.t+9.5;e.tgH=Math.max(e.tgH||0,1.5);e.act=null;e.hitT=.35;G.opN=(G.opN||0)+1;rlEv('보스 빈틈 → '+e.d.name);
  TX.push({x:e.x,y:e.y-e.h-8,v:'빈틈!',t:0,col:'#ffe08a',crit:true});PFQ.push({k:'st',t:0,life:1.5,L:[e]});sfx('k_spark')}
 if(OP39.length)OP39=OP39.filter(q=>!q.done&&!q.e.dead)}
/* ---- F. 완벽 회피: 버튼 스킬 남은 쿨타임 -0.5초 (2초에 한 번은 그대로) ---- */
function pd39(){for(const id in P.subs){if(!(P.subs[id]>0)||!SK[id]||SK[id].t!=='b'||!CHG[id])continue;const k=CHG[id].cd;if(P[k]>0)P[k]=Math.max(0,P[k]-.5)}if(P.subs.landslide&&P.s4cd>0)P.s4cd=Math.max(0,P.s4cd-.5)}
/* ---- G. 원수: 나를 쓰러뜨린 일반 몹이 다음 판에 "(전설의 시작) 이름"으로 돌아온다 ---- */
function nm39(e){return !!(e&&e.d&&ED[e.type]&&!e.d.boss&&!e.d.elite&&!(e.elite&&!e.nem)&&!e.d.duel&&!e.d.hero&&!e.d.herald&&!e.d.bounty&&!e.illu&&!e.cs36&&!e.fort&&!CK&&!G.cast&&!G.test)}
function nemTitle(ch){return '전설의 시작'+(ch>1?' '+ch+'장':'')}
function nemDeath(){try{if(!G||G.test)return;let k=(P.lhE&&P.lhE.d&&G.t-(P.lhT||-99)<.6)?P.lhE:null;if(!k)k=(P.nmE&&G.t-(P.nmT||-99)<5)?P.nmE:null;if(!k||!nm39(k))return;const o=SAVE.nem;
  if(k.nem&&o&&o.t===k.type){o.ch=Math.min(3,(o.ch||1)+1);say(k,'전설은 계속된다.','boss',3,1)}else SAVE.nem={t:k.type,ch:1};try{save()}catch(_){}}catch(_){}}
function nemUpd(){const o=SAVE.nem;if(!o||G.nemDone||G.test||G.cast||CK)return;if(!ED[o.t]||typeof o.t!=='string'){delete SAVE.nem;try{save()}catch(_){}return}const pc=csPct(G.mt);if(pc<20||pc>50||G.hd||DU||HPV||(G.boss&&!G.boss.dead)||G.intro||evBlocked())return;
 G.nemDone=1;const ch=Math.max(1,Math.min(3,o.ch|0||1)),p=ringPos(),e=spawnE(o.t,p.x,p.y);if(!e)return;e.og='i';e.nem=ch;e.elite=1;e.kbi=true;
 e.d=Object.assign({},e.d,{sc:(e.d.sc||1)*1.25});e.w*=1.25;e.h*=1.25;e.r*=1.25;e.hp*=4*(1+.25*(ch-1));e.max=e.hp;e.dmg*=1.6*(1+.1*(ch-1));e.xpm=(e.xpm||1)*4;e.nemName='('+nemTitle(ch)+') '+(ED[o.t].name||o.t);
 toast('⚔️ <b>'+e.nemName+'</b>',2600);say(e,'그날, 내가 널 쓰러뜨린 순간부터 전설은 시작됐다.','boss',3.4,1);snd('bossC',.5);rlEv('원수 등장 → '+e.nemName)}
function nemAI(e){if(!e.nemSay&&e.hp<e.max*.6){e.nemSay=1;say(e,e.nem>=3?'오늘이 마지막 장이다!':'오늘 '+(e.nem+1)+'장을 쓰겠군!','boss',2.6,1)}}
function nemDie(e){if(!e.nem||e.nemK)return;e.nemK=1;say(e,'전설이… '+e.nem+'장에서 끝나다니…','boss',3,1);TX.push({x:e.x,y:e.y-e.h-10,v:'복수 성공!',t:0,col:'#ffd23f',crit:true});const c=csUpOne();if(c)toast('⚔️ 복수 성공! <small>'+c+'</small>',2600);rlEv('복수 성공 → '+e.nemName);G.nemWin=1;delete SAVE.nem;try{save()}catch(_){}}
function nemDraw(){for(const e of E){if(e.dead||!e.nemName)continue;lc.save();lc.font='bold 6px sans-serif';lc.textAlign='center';lc.fillStyle='rgba(0,0,0,.6)';const X=LX(e.x),Y=LY(e.y-e.h-4);lc.fillText(e.nemName,X+.5,Y+.5);lc.fillStyle='#ffd23f';lc.fillText(e.nemName,X,Y);lc.restore()}}
/* ---- I. 다친 적이 세짐: 잃은 체력 1%당 공격 +0.5% (보스 +0.25%), 이동 +0.2% (최대 +20%, 보스 없음). 지금 체력으로 계산, 예고 시간은 그대로 ---- */
function wd39(e){const d=e.d;let k=0,ks=0;if(d.duel||d.hero||e.illu||e.being||e.hd39||e.hd||e.cs36||e.minion||d.minion)k=0;else if(d.boss)k=.25;else if(e.tr39||e.p39||e.nem||d.elite||e.elite){k=.5;ks=.2}
 const L=Math.max(0,Math.min(1,1-e.hp/e.max)),nd=1+k*L,ns=1+Math.min(.2,ks*L),od=e.w39D||1,os=e.w39S||1;if(nd!==od){e.dmg*=nd/od;e.w39D=nd}if(ns!==os){e.sp*=ns/os;e.w39S=ns}
 e.w39R=k>0&&e.hp<e.max*.3&&!e.rage&&!e.rgOn&&!e.ph2&&!e.being}
/* ---- J. 처형 (HAN 01-01 19:03): 때린 뒤 남은 체력이 그 한 방 피해의 50% 이하면 바로 처형. 기본 공격·대시·버튼 스킬만 ---- */
function ex39(e,h0,src){if(!e||e.dead||!(e.hp>0)||!e.d)return;if(!(src==='atk'||src==='dash'||(SK[src]&&SK[src].t==='b')))return;const dl=h0-e.hp;if(!(dl>0)||e.hp>dl*.5)return;const d=e.d;
 if(d.boss||d.duel||d.hero||e.illu||e.being||e.shU>G.t||e.shT>G.t||e.spawnT>0)return;execute(e)}
function ex39Do(e){if(e.dead)return;e.execd=1;G.exN=(G.exN||0)+1;const d=e.d,el=!!((d.elite||e.elite||e.cLead)&&!e.nem&&!d.boss),tr=el||e.nem||e.tr39||e.p39;
 if(!(G.t<(G.ex39W||0))){G.ex39W=G.t+.3;G.ex39C=0}G.ex39C++;const many=G.ex39C>3,rw=!(G.ex39R>G.t),sn=!(G.ex39N>G.t);if(rw)G.ex39R=G.t+.3;if(sn)G.ex39N=G.t+.3;const big=el&&!(G.ex39B>G.t)&&!many,fl=P.f<0?1:0;
 if(many){(SRC='execute',hitE)(e,e.hp+9,P.x,P.y,20,false);return}
 if(!big){FX.push({k:'spr',set:'xcut',x:e.x,y:e.y-e.h*.5,w:30,t:0,life:.24,flip:fl});if(tr)FX.push({k:'spr',set:'xskull',x:e.x,y:e.y-e.h-8,w:16,t:0,life:.55});TX.push({x:e.x,y:e.y-e.h-10,v:'처형',t:0,col:'#ffffff',sm:1});if(rw){P.mp=Math.min(P.mpMax,P.mp+2);awkGain(2)}if(sn)sfx('slash');(SRC='execute',hitE)(e,e.hp+9,P.x,P.y,30,false);return}
 G.ex39B=G.t+.6;P.pose={n:'exec',d:.42,t:0};P.zIn=.22;hsAdd(.05);const cy2=e.y-e.h*.5;
 FX.push({k:'spr',set:'xcut',x:e.x,y:cy2,w:50,t:0,life:.32,flip:fl});FX.push({k:'spr',set:'xskull',x:e.x,y:e.y-e.h-8,w:16,t:0,life:.55});
 if(SAVE.blood){FX.push({k:'spr',set:'xblood',x:e.x,y:e.y+3,w:30+e.h*.25,t:.02,life:.6,bot:1});FX.push({k:'spr',set:'xgore',x:e.x,y:cy2,w:34,t:0,life:.6});FX.push({k:'spr',set:'xpool',x:e.x,y:e.y+4,w:34,t:0,life:2.2,under:1});decal(e.x,e.y+2,'#4a0a10',6)}else part(e.x,cy2,'#3a3040',12,60,.6,2);
 TX.push({x:e.x,y:e.y-e.h-14,v:'처형',t:0,col:'#ffffff',crit:true});if(rw){P.mp=Math.min(P.mpMax,P.mp+5);awkGain(4)}addShake(2.6,.12);if(sn){sfx('k_bone')}P.lightT=.2;P.lightC='#ffffff';P.lightX=null;
 (SRC='execute',hitE)(e,e.hp+9,P.x,P.y,60,false)}
/* 일시정지 화면: 아이콘을 누르면 그 줄 바로 밑에 설명 + 계열·버튼/자동 표시 (다시 누르면 닫힘, 하나만) */
function pdc39(b){const box=$('pDesc'),ps=$('pauseStats');if(!box||!ps)return;const on=b.classList.contains('sel');ps.querySelectorAll('.pic').forEach(x=>x.classList.remove('sel'));if(on){box.classList.remove('on');return}b.classList.add('sel');const id=b.dataset.id,K=SK[id];let tg='';
 if(K){const fm=FAM[id],F=fm&&FAMN[fm],tag=(t,c)=>`<span style="display:inline-block;font-size:10px;padding:0 5px;margin:0 4px 4px 0;border-radius:6px;border:1px solid ${c};color:${c}">${t}</span>`;tg='<div>'+(F?tag(F[1],F[2]):tag('공용','#a8a0b8'))+tag(K.t==='b'?'버튼':'자동','#c8c0d8')+'</div>'}
 box.innerHTML=tg+descHTML(id);const g=b.closest('.pgrid');if(g)g.after(box);box.classList.add('on')}
