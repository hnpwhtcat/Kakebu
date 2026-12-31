# v12.35.4: 뼈 벽 입력 고치기 (손 뗀 위치, 모으던 스킬 취소, 쿨 0.5초 기억, 손가락 끊김, 안쪽 적 밀기, 기록)
# v12.35.3 은 git show 424e9af:game-dev/patch.py
def run(s):
    R=s.rep;I=s.infn
    R("$('skG').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();actx();try{$('skG').setPointerCapture(e.pointerId)}catch(_){}GSW={x:e.clientX,y:e.clientY,done:0}});$('skG').addEventListener('pointerup',()=>{if(GSW){if(!GSW.done)mortgageOn();else if(GSW.done===1)bwRelease()}GSW=null});$('skG').addEventListener('pointercancel',()=>{if(P&&P.chg&&P.chg.id==='bwall'){P.chg=null;$('skG').style.background=''}GSW=null});","$('skG').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();actx();try{$('skG').setPointerCapture(e.pointerId)}catch(_){}GSW={x:e.clientX,y:e.clientY,done:0,id:e.pointerId}});$('skG').addEventListener('pointerup',e=>{const q=GSW;if(!q||(q.id!=null&&e.pointerId!==q.id))return;GSW=null;if(!q.done){const dd=Math.hypot(e.clientX-q.x,e.clientY-q.y);if(dd>=BWPX&&P&&P.subs.bwall){GSW=q;const r=bwStart();GSW=null;if(r===null)bwRelease();else if(r==='pend'&&BWQ)BWQ.held=false}else{if(dd>=4&&G)G.bwTapMove=(G.bwTapMove||0)+1;mortgageOn()}}else if(q.done===1)bwRelease();else if(q.done===3&&BWQ)BWQ.held=false});['pointercancel','lostpointercapture'].forEach(ev=>$('skG').addEventListener(ev,e=>{const q=GSW;if(!q||(q.id!=null&&e.pointerId!==q.id))return;GSW=null;if(q.done===1)bwRelease();else if(q.done===3&&BWQ)BWQ.held=false}));")
    R("function bwReady(){return state==='play'&&G&&!G.paused&&!G.over&&P&&!P.dead&&!(P.revT>0)&&P.subs.bwall&&!((P.s7cd||0)>0)&&!P.chg&&P.mp>=mcost('bwall')}","const BWPX=10;let BWQ=null;function bwWhy(){if(!(state==='play'&&G&&!G.paused&&!G.over&&P&&!P.dead&&!(P.revT>0)))return 'state';if(!P.subs.bwall)return 'no';if((P.s7cd||0)>0)return 'cd';if(P.mp<mcost('bwall'))return 'mp';return null}function bwReady(){return bwWhy()===null&&!P.chg}function bwBlk(w){if(!G)return;G.bwB=G.bwB||{};G.bwB[w]=(G.bwB[w]||0)+1;if(w==='cd')TX.push({x:P.x,y:P.y-30,v:'뼈 벽 '+Math.ceil(P.s7cd)+'초',t:0,col:'#f0e2c0'});else if(w==='mp')useMP(mcost('bwall'));else if(w==='state'&&state==='play'&&!G.paused)TX.push({x:P.x,y:P.y-30,v:'지금은 뼈 벽을 못 세움',t:0,col:'#f0e2c0'})}function bwStart(){const w=bwWhy();if(w==='cd'&&P.s7cd<=.5){GSW.done=3;BWQ={t0:G.t,held:true};return 'pend'}if(w){GSW.done=2;bwBlk(w);return w}if(P.chg&&P.chg.id!=='bwall'){const o=P.chg;if(o.b)o.b.style.background='';P.chg=null;G.bwCx=(G.bwCx||0)+1}GSW.done=1;P.chg={id:'bwall',b:$('skG'),t:0,ox:GSW.x,oy:GSW.y,aim:null,bd:null,cx:0};return null}function bwTick(){if(BWQ){if(G.t-BWQ.t0>.7){BWQ=null;bwBlk('cd')}else if(!((P.s7cd||0)>0)){const q=BWQ;BWQ=null;if(q.held&&GSW&&GSW.done===3){if(bwStart()!==null)GSW.done=2}else{const w=bwWhy();if(w)bwBlk(w);else{if(P.chg&&P.chg.id!=='bwall'){const o=P.chg;if(o.b)o.b.style.background='';P.chg=null;G.bwCx=(G.bwCx||0)+1}P.mp-=mcost('bwall');useBtn('bwall',0,null);G.bwN=(G.bwN||0)+1;updSkillBtns()}}}}if(P.chg&&P.chg.id==='bwall'&&(!GSW||GSW.done!==1))bwRelease()}")
    R(" if(!GSW.done){if(dd<12||!P.subs.bwall)return;if(!bwReady()){GSW.done=2;if((P.s7cd||0)>0&&state==='play')TX.push({x:P.x,y:P.y-30,v:'뼈 벽 '+Math.ceil(P.s7cd)+'초',t:0,col:'#f0e2c0'});else if(P.mp<mcost('bwall'))useMP(mcost('bwall'));return}GSW.done=1;P.chg={id:'bwall',b:$('skG'),t:0,ox:GSW.x,oy:GSW.y,aim:null,bd:null,cx:0};return}});",' if(!GSW.done){if(dd<BWPX||!P.subs.bwall)return;bwStart();return}});')
    R("try{useBtn('bwall',cg,c.aim)}finally{P.bwD=null}updSkillBtns()}","try{useBtn('bwall',cg,c.aim)}finally{P.bwD=null}G.bwN=(G.bwN||0)+1;updSkillBtns()}")
    R("if(!useMP(mcost('bwall')))return;useBtn('bwall',0,a);updSkillBtns()}","if(!useMP(mcost('bwall')))return;useBtn('bwall',0,a);G.bwN=(G.bwN||0)+1;updSkillBtns()}")
    R('P.s1cd-=dt;P.s2cd-=dt;P.s2t-=dt;for(const t of P.trail)t.t+=dt;','P.s1cd-=dt;P.s2cd-=dt;P.s2t-=dt;P.s7cd=(P.s7cd||0)-dt;bwTick();for(const t of P.trail)t.t+=dt;')
    R('P.s7cd=(P.s7cd||0)-dt;P.s8cd','P.s7cd=(P.s7cd||0)-dt;bwTick();P.s8cd')
    R("  addShake(gw?5:2.5,gw?.35:.2);sfx('k_bone');sfx('boom');if(gw)TX.push(","  {const bd=P.bwD||34,sp=Math.atan2(h0+Lw*ct,Math.max(4,bd-Lw*st));let np=0;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||e.d.boss||e.d.duel||e.d.hero||e.d.stat||e.illu)continue;const dx=e.x-P.x,dy=e.y-P.y,d=Math.hypot(dx,dy);if(d>bd+6)continue;const ea=d<1?a:Math.atan2(dy,dx);if(Math.abs(angDiff(ea,a))>sp)continue;const x0=e.x,y0=e.y,RR=bd+e.r+10;e.x=P.x+Math.cos(ea)*RR;e.y=P.y+Math.sin(ea)*RR;obstPush(e,e.r);if(obstHit(e.x,e.y)){e.x=x0;e.y=y0;continue}e.kx=(e.kx||0)+Math.cos(ea)*110;e.ky=(e.ky||0)+Math.sin(ea)*110;e.act=null;e.stunT=Math.max(e.stunT||0,.25);np++}if(np&&G){G.bwPush=(G.bwPush||0)+np;part(cx,cy,'#e8dcc0',8,50,.35)}}\n  addShake(gw?5:2.5,gw?.35:.2);sfx('k_bone');sfx('boom');if(gw)TX.push(")
    R("' | 대지의 핵 '+(R.core||0)+(G.brkN?' | 보스 끊기 '+G.brkN:''));","' | 대지의 핵 '+(R.core||0)+(G.brkN?' | 보스 끊기 '+G.brkN:''));if(G.bwN||G.bwB||G.bwTapMove)L.push('뼈 벽: '+(G.bwN||0)+'번'+(G.bwB?' | 막힘 '+Object.entries(G.bwB).map(([k,v])=>({cd:'쿨타임',mp:'마나',state:'상태'}[k]||k)+' '+v).join(', '):'')+(G.bwCx?' | 모으던 스킬 취소 '+G.bwCx:'')+(G.bwPush?' | 밀어낸 적 '+G.bwPush:'')+(G.bwTapMove?' | 살짝 밀려 영혼 저당 '+G.bwTapMove:''));")
    # 황금 고블린: 도감 목록·도감 비율에서 빼기 (나오지 않는 몹)
    R("d.id!=='hyena2'&&","d.id!=='hyena2'&&d.id!=='goldgob'&&",2)
    # 레벨업 능력치 '마나 회복' 삭제 (HAN 16:58). 이어 하는 판은 포인트로 돌려줌
    R("mana:{t:'s',n:'마나 회복'","mana:{t:'s',off:1,n:'마나 회복'")
    R("delete P.subs.bfield;if(P.subs.desecrate){","delete P.subs.bfield;if(P.subs.mana){const n=P.subs.mana;delete P.subs.mana;if(P.free)delete P.free.mana;G.lvQ=(G.lvQ||0)+n;setTimeout(()=>{if(G&&!G.over)toast(`마나 회복이 사라졌다<br><small>포인트 ${n}개를 돌려받았다</small>`,3000)},1700)}if(P.subs.desecrate){")
    # ===== 후반 정리 (HAN 17:09 "응, 다 넣고 만들어") =====
    # 정예 한 번에 2마리 · 일반 몹 12 (정예 2면 8) — 성채 수비대·대습격·보스·결투·용사·현상금·전령은 빼고 셈
    R("function nwOk(n){if((G.nwT||0)>G.t||nCnt()+n>17)return false;",
      "function lateOn(){return !!(G&&!G.test&&(G.mt||0)>=300)}"
      "function elCnt(){let n=0;for(const e of E)if(!e.dead&&(e.d.elite||e.elite)&&!e.fort&&!e.hd&&!e.d.boss&&!e.d.duel&&!e.d.hero&&!e.d.bounty&&!e.d.herald&&!e.illu&&!e.minion&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&Math.abs(e.x-P.x)<VW*.85&&Math.abs(e.y-P.y)<VH*.85)n++;return n}"
      "function elFull(k){return lateOn()&&elCnt()+(k||0)>2}"
      "function nCap(){return lateOn()?(elCnt()>=2?8:12):15}"
      "function nwOk(n){if((G.nwT||0)>G.t||nCnt()+n>nCap()+2)return false;")
    R("const m=gT()<180?0:(gT()<240&&E.some(e=>!e.dead&&e.d.elite))?0:ELM();",
      "const m=gT()<180||elFull(1)?0:(gT()<240&&E.some(e=>!e.dead&&e.d.elite))?0:ELM();")
    R("Math.random()<.3*ELM()?'goblinChief':type==='grulokE'&&i===0&&gT()>=300&&Math.random()<.25?'grulokChief'",
      "Math.random()<.3*ELM()&&!elFull(1)?'goblinChief':type==='grulokE'&&i===0&&gT()>=300&&Math.random()<.25&&!elFull(1)?'grulokChief'")
    R("if(nCnt()>=15)return;","if(nCnt()>=nCap())return;")
    R("SN=Math.min(ri(3,5),15-nCnt())","SN=Math.min(ri(3,5),nCap()-nCnt())")
    R("for(let sc=0,gd=0;sc<SN&&gd<5;gd++){G.spawnAcc-=1;let type=wpickE(mapWaves()[min]);",
      "for(let sc=0,gd=0;sc<SN&&gd<5;gd++){G.spawnAcc-=1;let type=wpickE(mapWaves()[min]);if(ED[type]&&ED[type].elite&&elFull(1))continue;")
    R("if(K.sn>=1&&nwOk(E.filter(o=>!o.dead&&o.pk===K.id).length)){",
      "if(K.sn>=1&&!elFull(E.filter(o=>!o.dead&&o.pk===K.id&&(o.d.elite||o.elite)).length)&&nwOk(E.filter(o=>!o.dead&&o.pk===K.id).length)){")
    R("if(G.cSn[c]>=1&&nwOk(E.filter(o=>!o.dead&&o.camp===+c).length)){",
      "if(G.cSn[c]>=1&&!elFull(E.filter(o=>!o.dead&&o.camp===+c&&(o.d.elite||o.elite)).length)&&nwOk(E.filter(o=>!o.dead&&o.camp===+c).length)){")
    R("if(!E.some(o=>!o.dead&&o.type==='sKnight')){const p=ringPos(),o=spawnE('sKnight',p.x,p.y);",
      "if(!E.some(o=>!o.dead&&o.type==='sKnight')&&!elFull(1)){const p=ringPos(),o=spawnE('sKnight',p.x,p.y);")
    # 후반 정예 체력 +25% (성채·대습격 제외) · 후반 일반 몹 진행도·경험치 보너스 +90% → +40%
    R("e.dmg*=1+0.25*lk;e.lkG=1+0.9*lk}}",
      "e.dmg*=1+0.25*lk;e.lkG=1+0.4*lk}if(lateOn()&&d.elite&&!d.boss&&!G.elX&&!d.herald&&!d.bounty&&!d.duel&&!d.hero){e.hp*=1.25;e.max=e.hp}}")
    R("e=spawnE(t,x,y);e.fort=w;","e=(G.elX=1,spawnE(t,x,y));G.elX=0;e.fort=w;")
    R("G.noTr=1;const m=spawnE(tp,X!=null?X:P.x+Math.cos(a)*r,Y!=null?Y:P.y+Math.sin(a)*r);G.noTr=0;",
      "G.noTr=1;G.elX=1;const m=spawnE(tp,X!=null?X:P.x+Math.cos(a)*r,Y!=null?Y:P.y+Math.sin(a)*r);G.noTr=0;G.elX=0;")
    # 큰 붉은 예고는 몹·정예 합쳐 한 번에 2개 — 나머지는 예고 직전에서 차례를 기다림 (보스·결투·용사는 기다리지 않음)
    R("function warnC(x,y,r,life,col){life=wMin(life);WARN.push({k:'c',x,y,r,t:0,life,col:col||'#ff3030'})}",
      "function warnC(x,y,r,life,col){life=wMin(life);WARN.push({k:'c',x,y,r,t:0,life,col:col||'#ff3030',ow2:LACT&&LACT.t===G.t?LACT.e:null})}")
    R("function warnL(x,y,a,L,w,life,col){life=wMin(life);WARN.push({k:'l',x,y,a,L,w,t:0,life,col:col||'#ff3030'})}",
      "function warnL(x,y,a,L,w,life,col){life=wMin(life);WARN.push({k:'l',x,y,a,L,w,t:0,life,col:col||'#ff3030',ow2:LACT&&LACT.t===G.t?LACT.e:null})}")
    R("function warnCone(x,y,a,L,sp,life,col){life=wMin(life);WARN.push({k:'cone',x,y,a,L,sp,t:0,life,col:col||'#9fe0ff'})}",
      "function warnCone(x,y,a,L,sp,life,col){life=wMin(life);WARN.push({k:'cone',x,y,a,L,sp,t:0,life,col:col||'#9fe0ff',ow2:LACT&&LACT.t===G.t?LACT.e:null})}"
      "function tgFree(o){return !o||!o.d||o.d.boss||o.d.duel||o.d.hero||o.fort||o.hd||o.dead}"
      "function tgUpd(){if(!G||G.test)return;let run=0;const nw=[],q=[];for(const w of WARN){if(w.col!=='#ff3030'||w.k==='arrow')continue;if(w.hold){if(w.hold.dead)w.hold=null;else q.push(w);continue}if(w._q){if(w.t<w.life)run++;continue}w._q=1;nw.push(w)}"
      "const rel=new Set();for(const w of q){const o=w.hold;if(rel.has(o)){w.hold=null;continue}if(run<2||G.t-(o.tgS||0)>5){rel.add(o);o.tgH=0;w.hold=null;run++}}for(const w of q)if(w.hold&&rel.has(w.hold))w.hold=null;"
      "const seen=new Map();G.tgL=G.tgL||[];for(const w of nw){const o=w.own||w.ow2;if(seen.has(o)){if(seen.get(o))w.hold=o;else run++;continue}if(!tgFree(o)&&run>=2){o.tgH=999;o.tgS=G.t;w.hold=o;seen.set(o,1);G.tgL.push(o);G.tgHold=(G.tgHold||0)+1}else{seen.set(o,0);run++}}"
      "if(G.tgL.length)G.tgL=G.tgL.filter(o=>{if(o.dead||!(o.tgH>0))return false;if(!WARN.some(w=>w.hold===o)){o.tgH=0;return false}return true})}")
    R("for(const w of WARN)w.t+=dt;if(WARN.length)WARN=WARN.filter(w=>w.t<w.life&&!(w.own&&w.own.dead));",
      "tgUpd();for(const w of WARN)if(!w.hold)w.t+=dt;if(WARN.length)WARN=WARN.filter(w=>w.t<w.life&&!(w.own&&w.own.dead)&&!(w.hold&&w.hold.dead));")
    R("if(hvAI(e,dt,D,d,dx,dy)){e.mv=false;continue}",
      "if(e.tgH>0){e.tgH-=dt;e.mv=false;continue}if(hvAI(e,dt,D,d,dx,dy)){e.mv=false;continue}")
    R("for(const w of WARN){const k=w.t/w.life,a=(.45+.4*k)*(.8+.2*Math.sin(G.t*25)),S=1.15;if(w.t<0)continue;",
      "for(const w of WARN){const k=w.t/w.life,a=(.45+.4*k)*(.8+.2*Math.sin(G.t*25)),S=1.15;if(w.t<0||w.hold)continue;")
    # 후반: 작은 피해 숫자 숨김 (치명타·큰 피해·색 글자는 그대로)
    R("function num(x,y,v,col,crit){if(!SAVE.nums&&!col)return;",
      "function num(x,y,v,col,crit){if(!SAVE.nums&&!col)return;if(!crit&&!col&&lateOn()&&v<numThr()){G.numCut=(G.numCut||0)+1;return}")
    # 전투 중 말풍선은 정예·보스만 (주인공·동료·결투·이벤트 몹은 그대로)
    R("function say(o,txt,kind,life,force){if(!o||!txt||(o.d&&o.d.hero&&kind!=='boss'))return;",
      "function say(o,txt,kind,life,force){if(!o||!txt||(o.d&&o.d.hero&&kind!=='boss'))return;if(o!==P&&o.d&&ED[o.type]===o.d&&!o.noxp&&!o.d.boss&&!o.d.elite&&!o.elite&&!o.d.duel&&!o.d.herald&&!o.d.bounty&&!o.cIdle){if(G)G.sayCut=(G.sayCut||0)+1;return}")
    # 대시 중에도 모든 버튼 스킬 쿨타임이 흐름
    R("P.s1cd-=dt;P.s2cd-=dt;P.s2t-=dt;P.s7cd=(P.s7cd||0)-dt;bwTick();for(const t of P.trail)",
      "P.s1cd-=dt;P.s2cd-=dt;P.s2t-=dt;P.s3cd-=dt;P.s4cd-=dt;P.s6cd=(P.s6cd||0)-dt;P.s7cd=(P.s7cd||0)-dt;bwTick();P.s8cd=(P.s8cd||0)-dt;P.s9cd=(P.s9cd||0)-dt;P.s10cd=(P.s10cd||0)-dt;P.s11cd=(P.s11cd||0)-dt;P.s12cd=(P.s12cd||0)-dt;P.s13cd=(P.s13cd||0)-dt;P.s14cd=(P.s14cd||0)-dt;P.s15cd=(P.s15cd||0)-dt;for(const t of P.trail)")
    # 정예 세기: 화면 밖에서 다가오는 정예도 셈 · 후반 무리 하나엔 정예 1마리까지 · 순찰 무리도 상한을 지킴
    R("&&Math.abs(e.x-P.x)<VW*.85&&Math.abs(e.y-P.y)<VH*.85)n++;return n}function elFull",
      "&&Math.abs(e.x-P.x)<VW*1.3&&Math.abs(e.y-P.y)<VH*1.3)n++;return n}"
      "function neT(min){const L=(mapWaves()[min]||[]).filter(a=>ED[a[0]]&&!ED[a[0]].elite&&!ED[a[0]].boss);if(!L.length)return null;let t=0;for(const a of L)t+=a[1];let r=Math.random()*t;for(const a of L){r-=a[1];if(r<=0)return a[0]}return L[0][0]}"
      "function elFull")
    R("for(let i=0;i<n;i++){let tp=sup&&n>2&&i>=Math.ceil(n*.64)?sup:type;if(el&&i===0){tp=pickLd()||type;const nw={prairie:'lionk',grave:Math.random()<.5?'lwraith':'goatp',ice:'tyrant'}[G.map];if(nw&&G.mt>=200&&Math.random()<.4&&!E.some(e=>!e.dead&&e.type===nw))tp=nw}",
      "let elN=0;for(let i=0;i<n;i++){let tp=sup&&n>2&&i>=Math.ceil(n*.64)?sup:type;if(el&&i===0){tp=pickLd()||type;const nw={prairie:'lionk',grave:Math.random()<.5?'lwraith':'goatp',ice:'tyrant'}[G.map];if(nw&&G.mt>=200&&Math.random()<.4&&!E.some(e=>!e.dead&&e.type===nw))tp=nw}if(lateOn()&&ED[tp]&&ED[tp].elite&&!ED[tp].boss&&elN++>=1)tp=neT(min)||tp;")
    R("const C=Object.values(PKS).filter(K=>K.idle&&!K.arm&&!K.patF&&!K.ret&&(d=>d>VW*.8&&d<VW*2.6)(Math.hypot(K.x-P.x,K.y-P.y)));if(!C.length){G.ptT=10;return}",
      "const C=Object.values(PKS).filter(K=>K.idle&&!K.arm&&!K.patF&&!K.ret&&(d=>d>VW*.8&&d<VW*2.6)(Math.hypot(K.x-P.x,K.y-P.y))&&(!lateOn()||(!elFull(E.filter(o=>!o.dead&&o.pk===K.id&&(o.d.elite||o.elite)).length)&&nCnt()+E.filter(o=>!o.dead&&o.pk===K.id).length<=nCap()+2)));if(!C.length){G.ptT=10;return}")
    R("if(K.idle){if(Math.hypot(P.x-e.x,P.y-e.y)<(K.arm?(P.dashT>0?120:95):G.patOn&&!K.patF?(P.dashT>0?60:40):(P.dashT>0?95:62))||e.hp<e.max){packWake(K);",
      "if(K.idle){if(Math.hypot(P.x-e.x,P.y-e.y)<(K.arm?(P.dashT>0?120:95):G.patOn&&!K.patF?(P.dashT>0?60:40):(P.dashT>0?95:62))&&(!lateOn()||!elFull(E.filter(o=>!o.dead&&o.pk===K.id&&(o.d.elite||o.elite)).length))||e.hp<e.max){packWake(K);")
