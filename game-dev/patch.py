# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.33 때의 실제 예는 example_v1233.py
import json,os
H=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    A=json.load(open(H+'/art34.json'))
    j=lambda o:json.dumps(o,separators=(',',':'),ensure_ascii=False)
    # ---------- 새 그림 (anim22·hpfx 아래에 이어 붙임)
    R('const ED={};','Object.assign(ANIM,'+j(A['ANIM'])+');\nconst ED={};')
    R('"fb":[0,897,102,53,58.0,26.8]};','"fb":[0,897,102,53,58.0,26.8]};Object.assign(HFM,'+j(A['HFM'])+');')
    # ---------- 몬스터: 강철 방패병(로봇 그림, 주인공 키) · 성채 근위병(새)
    R("['rshield','강철 방패병',0,40,'heavy',240,13,20,8,'rshield','dust',{anim:'rshield',kbi:1,rsh:1}],",
      "['rshield','강철 방패병',0,48,'heavy',240,13,20,8,'rshield','dust',{anim:'rshield',kbi:1,rsh:1}],")
    R("['fassn','서리 암살자',0,24,'walk',58,56,14,6,'assn','dust',{anim:'fassn'}],",
      "['fassn','서리 암살자',0,24,'walk',58,56,14,6,'assn','dust',{anim:'fassn'}],\n ['cguard','성채 근위병',0,46,'heavy',120,15,14,7,'rshield','dust',{anim:'cguard',kbi:1,rsh:1,rshM:.25,grp:[2,3]}],")
    R("if(e.act==='atk'){vx=vy=0;e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;if(d<eR(e)+16){hurtP(e.dmg,false,e);addShake(2,.15)}sfx('slash')}if(e.at>=e.ad)e.act=null}",
      "if(e.act==='atk'){vx=vy=0;e.at+=dt;/* 방패로 밀치고 → 찌르기 */if(!e.h1&&e.at>=.3){e.h1=1;sfx('k_bone');if(d<eR(e)+12&&dx*e.f>-6){hurtP(e.dmg*.5,false,e);if(P.angel<=0)P.kx=e.f*90*P.res}}if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;if(d<eR(e)+28&&dx*e.f>-4&&Math.abs(dy)<16){hurtP(e.dmg,false,e);addShake(2,.15)}sfx('slash')}if(e.at>=e.ad)e.act=null}")
    R("if(e.cd<=0&&d<eR(e)+14){e.act='atk';e.at=0;e.ad=.9;e.hitAt=.55;e.hitDone=false;e.cd=1.6;e.f=dx<0?-1:1}}",
      "if(e.cd<=0&&d<eR(e)+22){e.act='atk';e.at=0;e.ad=1.15;e.hitAt=.64;e.hitDone=false;e.h1=0;e.cd=e.type==='cguard'?2.2:1.6;e.f=dx<0?-1:1}}")
    R("for(let i=0;i<IWAVES.length;i++){if(i>=1)IWAVES[i].push(['gnasher',.7]);","for(let i=0;i<IWAVES.length;i++){if(i>=2)IWAVES[i].push(['cguard',.55+i*.05]);if(i>=1)IWAVES[i].push(['gnasher',.7]);")
    R("fsoldier:['orcar','fassn'],","fsoldier:['orcar','fassn'],cguard:['fassn','orcar'],")
    R('"fassn":["성채"','"cguard":["성채","정면은 방패로 막는다 · 옆이나 뒤를 노려라","성채 문을 지키던 근위병. 얼어붙은 뒤에도 대열을 지킨다."],"fassn":["성채"')
    # ---------- 황금 고블린 이벤트 삭제 (그림은 남김)
    R("gob:{w:15,ph:'emL',max:2,go:()=>goldGob(),b:15},\n","")
    # ---------- 펫: 종류와 모습 모두 매 판 무작위, 바로 전과 다르게. 다시 사냥에서도 다시 뽑기
    R("HPET={k:pickPet(),s:Math.random()<.5?1:0}}","HPET=petRoll()}\nfunction petRoll(){const O=[];if(SAVE.pika)O.push('pika');if(SAVE.togepi)O.push('tg');if(SAVE.wolf)O.push('wolf');if(!O.length)return {k:'none',s:0};const lk=SAVE.petLastK,ls=SAVE.petLastS;let L=O.filter(k=>k!==lk);if(!L.length)L=O;const k=L[Math.random()*L.length|0],sk=k==='wolf'?0:(k===lk&&ls!=null?1-ls:Math.random()<.5?1:0);SAVE.petLastK=k;SAVE.petLastS=sk;try{save()}catch(_){}return {k,s:sk}}")
    R("$('againBtn').onclick=()=>{state='title';G=null;P=null;show('scrPrep');renderPrep()};","$('againBtn').onclick=()=>{state='title';G=null;P=null;pickTV();show('scrPrep');renderPrep()};")
    # ---------- 사냥 기록: 기본과 다른 설정만 한 줄
    R("\n L.push('빌드: '+Object.keys(P.subs)","""
 {const N={dens:'몬스터 수',ehp:'몬스터 체력',edmg:'몬스터 공격력',esp:'몬스터 속도',eldmg:'정예 공격력',elr:'정예 비율',bhp:'보스 체력',bdmg:'보스 공격력',xpm:'경험치'},o=[];for(const k in N){const v=SR(k);if(v!==100)o.push(N[k]+' '+v+'%')}if(SAVE.potm!=null&&SAVE.potm!==100)o.push('체력 물약 드롭 '+SAVE.potm+'%');if(SAVE.potMax!=null&&SAVE.potMax!==50)o.push('물약 최대 '+SAVE.potMax+'개');if(SAVE.ifr!=null&&SAVE.ifr!==3)o.push('피격 후 무적 '+(SAVE.ifr/10).toFixed(1)+'초');if(SAVE.surge===false)o.push('몰려오기 꺼짐');L.push('설정: '+(o.join(', ')||'모두 기본'))}
 L.push('빌드: '+Object.keys(P.subs)""")
    # ---------- 블러드 문: 가장자리만 어두운 핏빛 + 시작할 때 달 컷인
    R("drawPackMarks(cx,cy);drawHordeUI(cx,cy);","drawPackMarks(cx,cy);drawHordeUI(cx,cy);bmVig();if(BF&&BF.dc)dcDraw(BF);")
    R("function bmStart(){BM={t:0};G.bmDone=1;","function bmStart(){BM={t:0};G.bmDone=1;G.bmCI=G.boss&&!G.boss.dead?null:{t0:G.t};")
    R("function bmEnd(){","""function bmVig(){const k=G.bmA||0;if(k>.01&&!CK){const g=lc.createRadialGradient(VW/2,VH/2,Math.min(VW,VH)*.3,VW/2,VH/2,Math.hypot(VW,VH)*.55);g.addColorStop(0,'rgba(58,0,8,0)');g.addColorStop(1,'rgba(58,0,8,'+(.4*k).toFixed(3)+')');lc.fillStyle=g;lc.fillRect(0,0,VW,VH)}
 const C=G.bmCI;if(!C||!ASSET.hpfx)return;const t=G.t-C.t0;if(t>1.9||t<0||(G.boss&&!G.boss.dead)){G.bmCI=null;return}const w=Math.min(VW,VH)*.62,X=VW/2-w/2,Y=VH*.36-w/2,dr=(n,a)=>{const q=HFM[n];if(!q||a<=0)return;lc.globalAlpha=Math.min(1,a);lc.drawImage(ASSET.hpfx,q[0],q[1],q[2],q[3],X,Y,w,w*q[3]/q[2])};
 const fo=t>1.45?1-(t-1.45)/.45:1;dr('bmB',Math.min(1,t/.4)*(t<.5?1:Math.max(0,1-(t-.5)/.5))*fo);dr('bmA',Math.max(0,Math.min(1,(t-.5)/.5))*fo);lc.globalAlpha=1}
function bmEnd(){""")
    # ---------- 이벤트 관리자: 밖에서 돌던 큰 이벤트도 관리자의 단계 한도·쉬는 시간을 따른다
    R("const EVCAP={e:1,m:3,L:3,X:99};","""const EVCAP={e:1,m:3,L:3,X:99};
/* 큰 이벤트(관리자 안의 행군·균열·천둥신·폭풍 + 용사 파티·맹장·블러드 문·젖소): 한 판 최대 3번, 끝난 뒤 45초 쉼, 단계 한도도 함께 씀 */
const BIGK={robo:1,inv:1,god:1,storm:1},BIGMAX=3;
function bigOK(first){if(first)return true;if(!G.evC)return false;if(G.t<(G.evBusy||0)+45)return false;const ph=evPhase();if(!ph||(G.evP[ph]||0)>=EVCAP[ph])return false;return (G.bigN||0)<BIGMAX}
function bigGo(n,b){if(!G.evC){G.evC={};G.evP={};G.evRoll=20;G.evLast=G.t;G.evBusy=0}const ph=evPhase()||'e';G.evC[n]=(G.evC[n]||0)+1;G.evP[ph]=(G.evP[ph]||0)+1;G.bigN=(G.bigN||0)+1;G.evLast=G.t;G.evBusy=Math.max(G.evBusy,G.t+b);rlEv('큰 이벤트 '+G.bigN+'번째: '+n)}
function rlEv(t){if(!G||G.test||!G.rl)return;G.rl.ev=G.rl.ev||[];if(G.rl.ev.length>=58)G.rl.ev.splice(0,1);G.rl.ev.push([Math.round(G.t),t])}""")
    R("if((G.evC[k]||0)>=v.max)continue;","if((G.evC[k]||0)>=v.max)continue;if(BIGK[k]&&(G.bigN||0)>=BIGMAX)continue;")
    R("G.evC[k]=(G.evC[k]||0)+1;G.evP[ph]=(G.evP[ph]||0)+1;","G.evC[k]=(G.evC[k]||0)+1;G.evP[ph]=(G.evP[ph]||0)+1;if(BIGK[k]){G.bigN=(G.bigN||0)+1;rlEv('큰 이벤트 '+G.bigN+'번째: '+({robo:'강철 방패 행군',inv:'균열 침입자',god:'천둥신',storm:'폭풍'}[k]))}")
    R("if(evBlocked()||evAct()||G.boss&&!G.boss.dead||E.some(e=>e.d.hero&&!e.dead))G.duAt=Math.max(G.duAt,G.t+15);",
      "if(evBlocked()||evAct()||G.boss&&!G.boss.dead||E.some(e=>e.d.hero&&!e.dead)||(!G.duBig&&G.duR&&G.t>=G.duAt&&!bigOK()))G.duAt=Math.max(G.duAt,G.t+15);")
    R("if(!test){G.duMet=1;","if(!test){G.duMet=1;if(!G.duBig){G.duBig=1;bigGo('맹장 일기토',50)}")
    R("if(!G.bmR||G.t<G.bmAt||P.dead||P.revT>0||G.b2||G.mt>545||evBlocked()||BF&&BF.rest>0||BEING||G.suck)return;bmStart()}",
      "if(!G.bmR||G.t<G.bmAt||P.dead||P.revT>0||G.b2||G.mt>545||evBlocked()||BF&&BF.rest>0||BEING||G.suck||!bigOK())return;bigGo('블러드 문',60);bmStart()}")
    R("if(!G.lcR||G.lcDone||G.t<G.lcAt||P.dead||P.bare||G.intro||BM||evBlocked()||evAct()||BF&&BF.rest>0||BEING||G.suck||G.portals.length)return;G.lcDone=1;lcSpawn()}",
      "if(!G.lcR||G.lcDone||G.t<G.lcAt||P.dead||P.bare||G.intro||BM||evBlocked()||evAct()||BF&&BF.rest>0||BEING||G.suck||G.portals.length||!bigOK())return;G.lcDone=1;bigGo('길 잃은 젖소',30);lcSpawn()}")
    R("if(n<6&&G.hpW8<25)return;hpStart()}","if(n<6&&G.hpW8<25)return;const first=!(SAVE.hpM>0);if(!bigOK(first))return;bigGo('용사 파티',60);hpStart()}")
    R("if(o.t==='shrine'&&!o.st&&d<22&&!P.dead){o.st=1;o.ut=G.t;saveXP();shrineBuff(o.c)}",
      "if(o.t==='shrine'&&!o.st&&d<22&&!P.dead){if(HPV||(DU&&DU.on)||BEING||G.robo||STM2){if(!(o.qt>G.t)){o.qt=G.t+3;TX.push({x:o.x,y:o.y-40,v:'성소가 잠잠하다…',t:0,col:'#cfd8e6'})}}else{o.st=1;o.ut=G.t;saveXP();shrineBuff(o.c);G.evBusy=Math.max(G.evBusy||0,G.t+20);rlEv('성소')}}")
    # ---------- 젖소: 50%, 잡으면 피 묻은 코뚜레(판이 바뀌어도 유지)
    R("CKT=60,LCP=.15;","CKT=60,LCP=.5;")
    s.setfn('lcDie',"""function lcDie(e){sfx('moo');if(CK)return;SAVE.nose=(SAVE.nose||0)+1;try{save()}catch(_){}const n=SAVE.nose;TX.push({x:e.x,y:e.y-e.h-8,v:'🩸 피 묻은 코뚜레',t:0,col:'#ff8a7a',crit:true});setTimeout(()=>{if(G&&!G.over)toast('🩸 <b>피 묻은 코뚜레</b> '+Math.min(3,n)+'/3<br><small>'+(n>=3?'세 개가 모였다… 어딘가에서 붉은 불이 기다린다':'세 개를 모으면 무언가 열린다')+'</small>',3000)},400);rlEv('피 묻은 코뚜레 ('+n+'개)');addShake(2,.3)}""")
    # ---------- 위기 모닥불 + 해골 주사위 (탐험·보스 전 모닥불, 로브 남자 거래 삭제)
    a=s.t.find(" /* 위기·탐험 모닥불 */\n");b=s.t.find("\n",s.t.find("if(!G[xk]",a))+1;assert a>0 and 'cfX' in s.t[a:b] and s.t[b:].startswith(' /* 출혈·재생'),s.t[b:b+20]
    s.t=s.t[:a]+""" /* 위기 모닥불: 체력 30% 이하 + 물약 3개 이하가 5초 이어지면 (한 판 최대 2번) · 코뚜레 3개면 한 번 */
 dcUpd(dt);
 if(!P.dead&&!(P.revT>0)&&!BF&&!CK&&!HPV&&!(DU&&DU.on)&&!P.dcL&&(G.cfN||0)<2&&P.hp<=P.maxhp*.3&&(P.pot||0)<=3){G.crT=(G.crT||0)+dt;if(G.crT>=5){G.crT=0;G.cfN=(G.cfN||0)+1;campfire({r:100,msg:'🔥 꺼져가는 생명... 근처에 모닥불이 피어올랐다!<br><small>주황빛이 번지는 쪽으로!</small>'});if(BF)BF.cr=1;rlEv('위기 모닥불 '+G.cfN+'번째 (체력 '+Math.round(P.hp/P.maxhp*100)+'%, 물약 '+(P.pot||0)+')')}}else G.crT=0;
 if(!G.cfCow&&(SAVE.nose||0)>=3&&!BF&&!CK&&!HPV&&!(DU&&DU.on)&&!P.dead&&(G.mt||0)>=60&&!evBlocked()&&!(G.boss&&!G.boss.dead)){G.cfCow=1;campfire({r:100,msg:'🩸 피 묻은 코뚜레 세 개가 떨린다…<br><small>모닥불이 피어올랐다</small>'});rlEv('코뚜레 모닥불')}
"""+s.t[b:]
    R("riftUpd(dt);campCheck();","riftUpd(dt);")
    R("if(BF&&BF.used&&!BF._pact&&BF.rest>0&&BF.rest<9){BF._pact=1;pactPick()}","")
    R("function updCamp(dt){if(!BF)return;const B=BF;B.t+=dt;","function updCamp(dt){if(!BF)return;const B=BF;B.t+=dt;if(B.dc){B.dc.t+=dt;if(B.dc.t>=2.4&&!B.dc.sh){B.dc.sh=1;sfx('pick');TX.push({x:B.x,y:B.y-58,v:'🎲 '+B.dc.v+' · '+DCN[B.dc.v-1],t:0,col:'#f4e0b0',crit:true});rlEv('해골 주사위 '+B.dc.v+' '+DCN[B.dc.v-1])}}")
    R("ring(B.x,B.y,4,90,'#ffb040',.6,3)}","ring(B.x,B.y,4,90,'#ffb040',.6,3);campRest(B)}")
    R("if(B.rest<=0){B.st='die';B.t=0;toast('불이 사그라든다...',1400)}","if(B.rest<=0){B.st='die';B.t=0;if(B.dc&&!B.dc.done){B.dc.done=1;dcApply(B.dc.v)}else toast('불이 사그라든다...',1400)}")
    R("function updSit(dt){","""const DCN=['붉은 달','못 박힌 인형','죽은 척','빌린 목숨','망자의 왕','그림자의 검'],DCD=['적이 사나워진다 · 보상 2배','다음 보스 체력 -30% · 대신 화가 나 있다','30초 동안 적이 알아채지 못한다 · 그 뒤 모두 달려든다','다음에 쓰러지면 데스나이트로 30초 되살아난다 (물약 0)','60초 동안 쓰러뜨린 적이 아군이 된다 (최대 8) · 끝나면 등을 돌린다','그 존재의 그림자가 60초 돕는다 · 대가는 나중에 치른다'];
function campRest(B){if((SAVE.nose||0)>=3&&!CK){SAVE.nose-=3;try{save()}catch(_){}G.portals.push({x:B.x+46,y:B.y+2,kind:'cow',to:'cow',t:0,life:45});setTimeout(()=>{if(G&&!G.over)toast('🌀 코뚜레가 타오르며 붉은 포털이 열렸다…<br><small>안에서 수많은 발굽 소리가 들린다</small>',3000)},900);rlEv('소의 왕국 포털 (코뚜레 3개)')}
 if(!B.cr)return;const u=G.dcU||[];let L=[1,2,3,4,5,6].filter(v=>!u.includes(v));if(!L.length)L=[1,2,3,4,5,6];const v=L[Math.random()*L.length|0];G.dcU=u.concat(v);B.dc={t:0,v};sfx('k_bone')}
function dcDraw(B){const D=B.dc,t=D.t,X=B.x,Y0=B.y-34;if(t<2.4){const k=t/2.4,h=Math.abs(Math.sin(k*Math.PI*3))*(1-k)*14;hpSpr('dcr'+(Math.floor(t*14)%6),X,Y0-h,.8)}else hpSpr('dcf'+D.v,X,Y0,.9,Math.min(1,(t-2.4)/.2)*(B.st==='die'?Math.max(0,1-B.t/1.2):1))}
function dcApply(v){const n=DCN[v-1];toast('🎲 <b>'+n+'</b><br><small>'+DCD[v-1]+'</small>',3200);sfx('boss');rlEv('주사위 효과: '+n);
 if(v===1){if(BM)BM.t=0;else bmStart()}else if(v===2)G.dcDoll=1;else if(v===3){G.dcHide=G.t+30;G.dcHideOn=1;for(const e of E)e.dcSeen=0}else if(v===4)G.dcLife=1;else if(v===5)G.dcKing={u:G.t+60,n:0};else if(v===6)dcShade()}
function dcUpd(dt){
 if(G.dcHideOn&&G.t>=G.dcHide){G.dcHideOn=0;for(const e of E)if(!e.dead)e.dcSeen=1;for(const id in PKS){const K=PKS[id];if(K.idle)packWake(K)}toast('💀 들켰다! 모두 달려든다',2000);sfx('boss');addShake(3,.3);rlEv('죽은 척 끝 → 모두 달려듦')}
 const K=G.dcKing;if(K&&(G.t>=K.u||P.dead)){G.dcKing=null;let n=0;for(const c of CMP)if(c.rz&&!c.gone){c.gone=1;G.noTr=1;const e=spawnE(c.rz,c.x,c.y);G.noTr=0;if(e){e.spawnT=0;e.noxp=1;e.hp=e.max*.6;n++;part(c.x,c.y-6,'#7a40c0',8,30,.5)}}if(n){toast('☠️ 망자들이 등을 돌린다!',2000);sfx('boss')}rlEv('망자의 왕 끝 (아군 '+K.n+', 등 돌림 '+n+')')}
 if(P.dcL){const L=P.dcL;L.t-=dt;const k=G.kills-L.k0,bo=L.b?(L.b.dead?1:(L.h0-L.b.hp)/L.b.max):0,ok=L.b?bo>=.1:k>=25;if(!L.tx||G.t-L.tx>1){L.tx=G.t;TX.push({x:P.x,y:P.y-44,v:(L.b?'보스 '+Math.min(10,Math.max(0,Math.round(bo*100)))+'/10%':'처치 '+Math.min(25,k)+'/25')+' · '+Math.max(0,Math.ceil(L.t))+'초',t:0,col:'#ffb0c0',sm:1})}
  if(ok){P.dcL=null;P.hp=Math.max(P.hp,Math.round(P.maxhp*.5));P.pot=(P.pot||0)+10;toast('🩸 빌린 목숨을 갚았다!<br><small>체력 50% · 물약 +10</small>',2400);sfx('evo');rlEv('빌린 목숨 성공')}
  else if(L.t<=0){P.dcL=null;if(P.dkT>0)endDK();P.hp=Math.max(1,Math.round(P.maxhp*.1));toast('🩸 빌린 목숨을 갚지 못했다…<br><small>체력 10%</small>',2400);sfx('boss');rlEv('빌린 목숨 실패')}}
 if(G.dcBeAt&&G.t>=G.dcBeAt&&!BEING&&!(G.boss&&!G.boss.dead)&&!HPV&&!(DU&&DU.on)&&!P.dead&&!FIN&&!CK){G.dcBeAt=0;spawnBeing();rlEv('그림자의 대가: 그 존재가 찾아옴')}}
function dcRaise(e){const d=e.d,A=ANIM[d.anim],id='rz_'+d.anim;if(!ANIM[id])ANIM[id]={idle:A.idle,run:A.walk,atk:A.atk||A.walk};G.dcKing.n++;CMP.push({id,T:{n:d.name,sp:Math.max(45,Math.min(90,d.sp*1.3)),cd:.8,rng:18,keep:10,m:.55,lines:['','','']},x:e.x,y:e.y,t:0,life:999,st:'fight',f:e.f||1,at:9,cd:.6,h:e.h,mv:false,sum:1,rz:e.type});part(e.x,e.y-6,'#9a60e0',10,30,.5);TX.push({x:e.x,y:e.y-e.h-6,v:'일어나라',t:0,col:'#c8a0ff',sm:1})}
function dcShade(){const p=ringPos();CMP.push({id:'shade',shade:1,T:{n:'그 존재의 그림자',sp:85,cd:.55,rng:22,keep:12,m:1.6,tx:'sweep',kb:90,lines:['…','','…다시 만나게 될 거다.']},x:p.x,y:p.y,t:0,life:60,st:'in',f:p.x<P.x?1:-1,at:9,cd:.5,h:26,mv:true,sum:1});G.dcBeAt=G.t+60+rand(60,150)}
function dcShadeDraw(c){const C=ASSET.k[0]&&ASSET.k[0].cnt;if(!C)return;let n;if(c.at<.4)n='atk'+Math.min(C.atk-1,Math.floor(c.at/.4*C.atk));else if(c.mv)n='walk'+(Math.floor(c.t*10)%C.walk);else n='idle'+(Math.floor(c.t*4)%C.idle);ell(LX(c.x),LY(c.y+12),9,2.2,'rgba(0,0,0,.3)');drawShadowK(c.x,c.y+12,c.f,n,c.st==='out'?.55:.85)}
function updSit(dt){""")
    R(" if(CK){P.hp=1;P.inv=9;if(CK.st!=='win')CK.fail=1;return}\n"," if(CK){P.hp=1;P.inv=9;if(CK.st!=='win')CK.fail=1;return}\n if(G.dcLife&&!P.dcL){G.dcLife=0;P.hp=P.maxhp;P.inv=1.5;P.pot=0;const b=G.boss&&!G.boss.dead?G.boss:null;P.dcL={t:30,k0:G.kills,b,h0:b?b.hp:0};startDK();P.dkT=30;toast('🩸 <b>빌린 목숨</b>!<br><small>30초 안에 '+(b?'보스 체력 10%만큼 피해':'25마리 처치')+' · 물약 0</small>',2600);rlEv('빌린 목숨 발동');return}\n")
    R("if(d.elite&&!d.boss&&!G.noTr&&G.t>1)rollTraits(e);","if(d.boss&&G&&G.dcDoll&&!G.test&&!CK){G.dcDoll=0;e.hp*=.7;e.max=e.hp;e.dmg*=1.25;e.sp*=1.15;setTimeout(()=>{if(!e.dead)TX.push({x:e.x,y:e.y-e.h-10,v:'못 박힌 인형: 체력 -30% · 분노',t:0,col:'#ff9a8a',crit:true})},900);rlEv('못 박힌 인형 → '+d.name)}if(d.elite&&!d.boss&&!G.noTr&&G.t>1)rollTraits(e);")
    R("if(!d.boss&&!e.noxp&&!e.minion&&!d.stat){DEADQ.push(","if(G.dcKing&&G.dcKing.n<8&&G.t<G.dcKing.u&&!d.boss&&!d.elite&&!e.noxp&&!e.minion&&!d.stat&&!d.hero&&!d.duel&&ANIM[d.anim]&&ANIM[d.anim].walk)dcRaise(e);if(!d.boss&&!e.noxp&&!e.minion&&!d.stat){DEADQ.push(")
    R("lc.strokeStyle='#ffd23f';lc.lineWidth=1;lc.beginPath();lc.ellipse(RP(LX(c.x))","lc.strokeStyle=c.rz?'#a070ff':'#ffd23f';lc.lineWidth=1;lc.beginPath();lc.ellipse(RP(LX(c.x))")
    R("function drawCMP(c){if(c.down)return;","function drawCMP(c){if(c.down)return;if(c.shade){dcShadeDraw(c);return}")
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){","function hitE(e,dmg,sx,sy,kb,melee,crit){if(e&&G&&G.dcHideOn)e.dcSeen=1;")
    R("if(e.spawnT>0){e.spawnT-=dt;continue}","if(e.spawnT>0){e.spawnT-=dt;continue}if(G.dcHideOn&&!e.dcSeen&&!e.d.boss&&!e.d.hero&&!e.d.duel&&!e.being){e.kx*=.8;e.ky*=.8;e.mv=false;e.act=null;continue}")
    # ---------- 영웅 파티: 퇴마사, 무작위 구성
    R("['kail','궁수 카일라',0,50,'walk',5200,62,18,0,'n22','dust',{elite:1,kbi:1,hero:1,sc:1.1,anim:'kail'}],",
      "['kail','궁수 카일라',0,50,'walk',5200,62,18,0,'n22','dust',{elite:1,kbi:1,hero:1,sc:1.1,anim:'kail'}],\n ['exo','퇴마사 그레고르',0,50,'walk',5200,40,14,0,'n22','dust',{elite:1,kbi:1,hero:1,sc:1.1,anim:'exo'}],")
    R("const HPK=['leon','elis','balt','kail'],HPP={leon:[42,4],kail:[54,-46],elis:[67,-16],balt:[60,44]},HPR={leon:1.35,elis:.85,balt:.85,kail:.8};",
      "const HPA=['leon','elis','balt','kail','exo'];let HPK=HPA.slice(0,4);const HPP={leon:[42,4],kail:[54,-46],elis:[67,-16],balt:[60,44],exo:[74,22]},HPR={leon:1.35,elis:.85,balt:.85,kail:.8,exo:.85};")
    R("['balt','흥, 잔챙이들 사이에 볼만한 게 하나 있었군.'],","['balt','흥, 잔챙이들 사이에 볼만한 게 하나 있었군.'],['exo','성수가 끓는군. 이 땅의 망자는 오늘로 끝이다.'],")
    R("kail:['…빗나갔네.']},","kail:['…빗나갔네.'],exo:['주여… 이 망자를… 부디…']},")
    R("kail:'카일라! 물러서라 했거늘…!'}","kail:'카일라! 물러서라 했거늘…!',exo:'그레고르 신부님!'}")
    R("kail:'카일라, 안 돼!'}","kail:'카일라, 안 돼!',exo:'신부님…!'}")
    R("kail:'…성급한 녀석 같으니.'}","kail:'…성급한 녀석 같으니.',exo:'흥, 늙은 신부가 먼저 가다니.'}")
    R("balt:'영감님까지…'}}","balt:'영감님까지…',exo:'아저씨…!'},exo:{leon:'단장… 빛이 꺼지는군.',elis:'아가씨…! 곧 정화해 주마!',balt:'고집쟁이 영감… 편히 쉬게.',kail:'꼬마 궁수까지… 용서 못 한다!'}}")
    R("kail:'…다음엔 심장을 맞힌다.'},","kail:'…다음엔 심장을 맞힌다.',exo:'이 성수가 마르기 전에, 반드시 돌아온다!'},")
    R("kail:'…잡았다.'}};","kail:'…잡았다.',exo:'정화… 완료.'}};")
    R("const T=[3.9,5.8,7.2,8.2];while(V.i<4&&V.t>T[V.i]){const q=HPL.in[V.i++],","const T=[3.9,5.8,7.2,8.2],QL=HPL.in.filter(q=>HPK.includes(q[0]));while(V.i<4&&V.t>T[V.i]){const q=QL[V.i++]||HPL.in[0],")
    R("function hpStart(test){if(HPV)return;","function hpStart(test){if(HPV)return;HPK=window.HPKF?window.HPKF.slice():(!test&&!(SAVE.hpM>0))?HPA.slice(0,4):['leon'].concat(HPA.slice(1).sort(()=>Math.random()-.5).slice(0,3));HWF=[];HWP=[];")
    R("' | 순서: '","' | 파티: '+HPK.map(hpNm).join('·')+' | 순서: '")
    R("pc||0)+'회 | 치료 '+(V.hl||0)+'회'","pc||0)+'회 | 치료 '+(V.hl||0)+'회 | 사슬 '+(V.chN||0)+'번 걸림·'+(V.cb||0)+'번 끊음 | 끌려감 '+(V.pl||0)+'번 (피함 '+(V.pe||0)+') | 영창 끊음 '+(V.mc||0)+'회 | 의식 끊음 '+(V.rc2||0)+'회 | 성수 위 '+Math.round(V.hw||0)+'초'")
    R("${HPK.map(k=>`<canvas","${HPA.map(k=>`<canvas");R("width:23%","width:18%")
    R("'레온하르트 · 엘리시아 · 발타자르 · 카일라'","'레온하르트 · 엘리시아 · 발타자르 · 카일라 · 그레고르'")
    # 숨은 규칙(레온 곁 엘리시아 피해 절반) 삭제 → 보이는 수호의 사슬: 묶인 동료가 받는 피해의 60%를 레온하르트가 대신 받는다
    R("if(e&&e.type==='elis'&&HPV&&E.some(o=>!o.dead&&o.type==='leon'&&!o.hpI&&Math.hypot(o.x-e.x,o.y-e.y)<150))dmg*=.5;",
      "if(e&&HPV&&HPV.ch&&HPV.ch.b===e&&HPV.st==='on'&&!HPV.chIn&&!e.hpI&&!HPV.ch.a.dead&&!HPV.ch.a.hpI){const L=HPV.ch.a,sh=dmg*.6;dmg*=.4;HPV.chIn=1;try{hitE(L,sh,sx,sy,0)}finally{HPV.chIn=0}}")
    # 레온하르트: 수호의 사슬 · 끌어당기기
    R("if(e.cA==null){e.ct=.6;e.cA=.5;e.cG=3;e.cC=1;e.cJ=16}","if(e.cA==null){e.ct=.6;e.cA=.5;e.cG=3;e.cC=1;e.cJ=16;e.cL=1.5;e.cP=6}")
    R("e.ct-=dt;e.cA-=dt;e.cG-=dt;e.cC-=dt;e.cJ-=dt;","e.ct-=dt;e.cA-=dt;e.cG-=dt;e.cC-=dt;e.cJ-=dt;e.cL-=dt;e.cP-=dt;")
    R("if(big&&e.cJ<=0&&d<170&&hpBig(3)){","""{const V=HPV;if(V&&V.st==='on'&&!V.ch&&e.cL<=0){const al=lkPick(e);if(al){S('link',9);e.lk=al;return[0,0]}e.cL=1}
    const el=E.find(o=>!o.dead&&o.type==='elis');if(V&&V.st==='on'&&!V.drag&&e.cP<=0&&d>40&&d<190&&(el&&Math.hypot(P.x-el.x,P.y-el.y)<85||d>120)){S('pull',9);e.cP=12;return[0,0]}}
   if(big&&e.cJ<=0&&d<170&&hpBig(3)){""")
    R("  S('mv',1);return[0,0]},\n elis(e,dt","""  if(e.cs==='link'){fr('guard',1);if(!e.n&&t>.25){e.n=1;const V=HPV,b=e.lk;if(V&&b&&!b.dead&&!b.hpI){V.ch={a:e,b,t:0};V.chN=(V.chN||0)+1;hpEv('수호의 사슬 → '+hpNm(b.type));sfx('bell');say(e,'내 뒤에 있어라, '+hpNm(b.type)+'!','boss',1.6,1)}}if(t>.65)S('mv',1);return[0,0]}
  if(e.cs==='pull'){const V=HPV;if(!e.n){e.n=1;face();hfx('tsr',e.x,e.y-6,1);say(e,'이리 와라!','boss',1.2,1);sfx('k_bone');snd('roarC',.35)}fr('guard',1);
   if(e.n===1&&t>=.8){e.n=2;if(!V||P.dashT>0||P.dashInv>0||d>230||P.dead||P.revT>0){if(V)V.pe=(V.pe||0)+1;TX.push({x:P.x,y:P.y-30,v:'피했다!',t:0,col:'#cfe8ff'});if(V)hpEv('끌어당김 피함');S('mv',1);e.cP=7;return[0,0]}V.pl=(V.pl||0)+1;hpEv('끌어당김');V.drag={t:0,x0:P.x,y0:P.y,e};sfx('dash');addShake(2,.15)}
   if(e.n===2&&(!V||!V.drag)){S('cmb',9);e.at=.25}if(t>2.5)S('mv',1);return[0,0]}
  S('mv',1);return[0,0]},
 elis(e,dt""")
    # 발타자르: 유성 영창 중 많이 맞으면 끊김
    R("if(e.cs==='mv'){face();if(e.cM<=0&&d<190&&big&&hpBig(3.4)){S('met');e.cM=12;","if(e.cs==='mv'){face();if(e.cM<=0&&d<190&&big&&hpBig(3.4)){S('met');e.cM=12;e.h0=e.hp;hpWarn(e,'영창을 끊어라!');")
    R("if(e.cs==='met'){face();","if(e.cs==='met'){if(HPV&&e.n<2&&e.hp<(e.h0||e.hp)-e.max*.08){HPZ=HPZ.filter(z=>z.e!==e||z.d);WARN=WARN.filter(w=>w.own!==e);HPV.mc=(HPV.mc||0)+1;hpEv('영창 끊음');hpWarn(e,'영창이 끊겼다!');say(e,'크윽… 집중이!','boss',1.4,1);S('hit');return[0,0]}face();")
    R("if(t>3.6)S('mv');return[0,0]}","if(t>3.6)S('mv');return[0,0]}\n  if(e.cs==='hit'){fr(t<.35?'hit':'back');if(t>.9)S('mv');return[0,0]}")
    # 퇴마사: 성수를 던지고, 장판 위에서는 데스나이트 변신 시간이 빨리 준다
    R("\n goatp(e,dt,d,dx,dy,ux,uy,sp){","""
 exo(e,dt,d,dx,dy,ux,uy,sp){e.asl=1;if(e.cA==null){e.cA=1.4;e.cR=8}e.at=(e.at||0)+dt;if(hpEnt(e,dt))return[0,0];e.cA-=dt;e.cR-=dt;const V=HPV,t=e.at,S=s=>{e.cs=s;e.at=0;e.n=0;e.h0=e.hp},face=()=>{e.f=dx<0?-1:1},fr=(a,i)=>{e.dfr=[a,i||0]},big=!(e.fogT>G.t);
  if(e.cs==='mv'){face();if(e.cR<=0&&d<180&&big&&hpBig(2.6)){S('rit');e.cR=13;say(e,'이 땅을 정화한다!','boss',1.8,1);hpWarn(e,'의식을 끊어라!');sfx('bell');return[0,0]}
   if(e.cA<=0&&d<190&&HWP.filter(z=>z.t<z.life).length<3){S('thr');e.cA=rand(3.4,4.4);return[0,0]}
   const v=hpKite(e,d,ux,uy,sp,70,104);if(e.mvv)fr('walk',Math.floor(e.t*7)%4);else fr('idle',Math.floor(e.t*2)%2);return v}
  if(e.cs==='thr'){if(t<.45)face();fr('throw',t<.2?0:t<.45?1:t<.65?2:3);if(!e.n&&t>.5){e.n=1;sfx('shot');const m=P.moving?1:0;HWF.push({x0:e.x+e.f*12,y0:e.y-e.h*.3,x1:P.x+(P.ax||0)*22*m,y1:P.y+8+(P.ay||0)*18*m,t:0,T:.6,e})}if(t>.95)S('mv');return[0,0]}
  if(e.cs==='rit'){fr('rit',t<.4?0:t<.9?1:t<1.5?2:3);if(!e.n&&V&&e.hp<e.h0-e.max*.08){S('hit');V.rc2=(V.rc2||0)+1;hpEv('의식 끊음');hpWarn(e,'의식이 끊겼다!');return[0,0]}if(!e.n&&t>1.5){e.n=1;sfx('bell');for(const [ox,oy] of [[0,0],[-46,10],[46,-8]])hwPool(P.x+ox,P.y+10+oy,e,1)}if(t>2.2)S('mv');return[0,0]}
  if(e.cs==='hit'){fr('hit',t<.3?0:1);if(t>.8)S('mv');return[0,0]}
  S('mv');return[0,0]},
 goatp(e,dt,d,dx,dy,ux,uy,sp){""")
    R("const HFQ={jud:","const HFQ={tsr:[['tsr0',.08],['tsr1',.12],['tsr2',.16],['tsr3',.24]],jud:")
    R("function hpFxDraw(top){","function hpFxDraw(top){if(!top)hwDrawG();")
    R("function hpDraw(){hpFxDraw(1);","function hpDraw(){hpFxDraw(1);chDraw();hwDraw();")
    R("function hpUpd(dt){hpZone(dt);hpFxUpd(dt);","function hpUpd(dt){hpZone(dt);hpFxUpd(dt);hwUpd(dt);chUpd(dt);")
    R("function hpBig(t){","""let HWF=[],HWP=[];
function hwPool(x,y,e,big){HWP.push({x,y,t:0,life:big?5:6.5,r:big?24:28,e})}
function hwUpd(dt){for(const f of HWF){f.t+=dt;if(f.t>=f.T&&!f.d){f.d=1;hwPool(f.x1,f.y1,f.e);sfx('k_spark')}}if(HWF.length)HWF=HWF.filter(f=>!f.d);if(!HWP.length)return;
 let on=0;for(const z of HWP){z.t+=dt;if(z.t>.2&&z.t<z.life&&Math.hypot((P.x-z.x)/z.r,(P.y+8-z.y)/(z.r*.45))<1)on=1}HWP=HWP.filter(z=>z.t<z.life+.7);
 const V=HPV;if(on&&V&&V.st==='on'&&P.dkT>0){const q=dt*1.5;V.k0=Math.max(0,V.k0-q);P.dkT=Math.max(0,P.dkT-q);V.hw=(V.hw||0)+dt;if(!(V.hwT>G.t)){V.hwT=G.t+1.8;TX.push({x:P.x,y:P.y-36,v:'성수: 변신 시간이 줄어든다',t:0,col:'#fff0b0',sm:1})}}
 if(!V)HWF=[]}
function hwDraw(){for(const f of HWF){const k=Math.min(1,f.t/f.T),x=f.x0+(f.x1-f.x0)*k,y=f.y0+(f.y1-f.y0)*k-Math.sin(k*Math.PI)*34;hpSpr('hwf'+(Math.floor(f.t*12)%4),x,y,1,1)}}
function hwDrawG(){for(const z of HWP){const s=z.r/28;if(z.t<z.life){if(z.t>.15)hpSpr('hwp'+(Math.floor(z.t*6)%4),z.x,z.y,s,Math.min(1,(z.t-.15)/.2)*.9)}else hpSpr('hwq'+Math.min(3,Math.floor((z.t-z.life)/.7*4)),z.x,z.y,s,.85);if(z.t<.4)hpSpr('hws'+Math.min(3,Math.floor(z.t/.1)),z.x,z.y+4,s,1)}}
/* 수호의 사슬 · 끌어당기기 */
function lkPick(L){const A=hpLive().filter(o=>o!==L&&!o.hpI&&o.cs!=='run'&&Math.hypot(o.x-L.x,o.y-L.y)<150);if(!A.length)return null;return A.find(o=>o.type==='elis')||A.sort((a,b)=>a.hp/a.max-b.hp/b.max)[0]}
function chUpd(dt){const V=HPV;if(!V)return;const C=V.ch;if(C){C.t+=dt;const a=C.a,b=C.b,far=Math.hypot(a.x-b.x,a.y-b.y)>165;if(a.dead||b.dead||a.cs==='run'||b.cs==='run'||far||V.st!=='on'){V.ch=null;if(!a.dead&&!b.dead&&V.st==='on'){V.cb=(V.cb||0)+1;hpEv('사슬 끊음'+(far?' (멀어짐)':''));TX.push({x:(a.x+b.x)/2,y:(a.y+b.y)/2-20,v:'사슬이 끊어졌다!',t:0,col:'#fff0c0',crit:true});sfx('k_spark')}V.chB={x:(a.x+b.x)/2,y:(a.y+b.y)/2-3,a:Math.atan2(b.y-a.y,b.x-a.x),t:0};if(!a.dead)a.cL=10}}
 if(V.chB){V.chB.t+=dt;if(V.chB.t>.5)V.chB=null}
 const D=V.drag;if(D){D.t+=dt;const e=D.e,tx=e.x+e.f*24,ty=e.y+2,k=Math.min(1,D.t/.32),q=1-(1-k)*(1-k);if(e.dead||P.dead){V.drag=null;return}P.x=D.x0+(tx-D.x0)*q;P.y=D.y0+(ty-D.y0)*q;P.dashT=0;P.kx=P.ky=0;if(k>=1){V.drag=null;P.stunT=Math.max(P.stunT||0,.2);sfx('k_bone');addShake(2,.12)}}}
function rsA(a){return Math.cos(a)<0?[a-Math.PI,-1]:[a,1]}
function chDraw(){const V=HPV;if(!V)return;const C=V.ch;if(C){const a=C.a,b=C.b,ax=a.x+a.f*6,ay=a.y-4,bx=b.x,by=b.y-2,L=Math.hypot(bx-ax,by-ay),an=Math.atan2(by-ay,bx-ax),q=HFM.tcs0;if(q&&L>4){const tl=q[2]/2,n=Math.max(1,Math.ceil(L/tl)),sp=n>1?(L-tl)/(n-1):0,fi=Math.floor(G.t*8)%4,[r,f]=rsA(an),c=Math.cos(an),s=Math.sin(an),al=Math.min(1,C.t/.3)*.9;
   for(let i=0;i<n;i++)hpSpr('tcs'+fi,ax+c*sp*i,ay+s*sp*i,1,al,r,f);
   if(C.t<.4){const [r2,f2]=rsA(an+Math.PI);hpSpr('tca'+Math.min(3,Math.floor(C.t/.1)),bx,by,1,1,r2,f2)}else hpSpr('tca0',bx,by,.8,.6+.2*Math.sin(G.t*6))}}
 if(V.chB){const B=V.chB,[r,f]=rsA(B.a);hpSpr('tcb'+Math.min(3,Math.floor(B.t/.125)),B.x,B.y,1,1,r,f)}
 const D=V.drag;if(D){const e=D.e,an=Math.atan2(P.y-e.y,P.x-e.x),[r,f]=rsA(an),[r2,f2]=rsA(an+Math.PI);hpSpr('tdt'+Math.min(3,Math.floor(D.t/.08)),P.x,P.y-4,1,.85,r2,f2);hpSpr('tch'+(D.t<.1?0:D.t<.18?1:D.t<.26?2:3),P.x,P.y-6,1,1,r,f)}}
function hpBig(t){""")
    # ---------- 뼈 벽: 누르면 가장 위험한 쪽으로
    R("else if(id==='bwall'){const dkw=P.dkT>0,gw=Math.random()<(l>=4?.15:.1),a=dmAim(aim),","else if(id==='bwall'){const dkw=P.dkT>0,gw=Math.random()<(l>=4?.15:.1),a=aim!=null?aim:bwAim(),")
    R("else if(id==='bwall'){const a=dmAim(P.chg.aim),","else if(id==='bwall'){const a=P.chg.aim!=null?P.chg.aim:bwAim(),")
    R("function dmAim(aim){","""/* 뼈 벽 방향: 날아오는 공격 → 예고 중인 큰 공격 → 보스·정예 → 적이 많은 쪽 → 앞 */
function bwAim(){let best=null,bt=9;for(const b of EB){const vx=b.vx||0,vy=b.vy||0,v=Math.hypot(vx,vy),dx=P.x-b.x,dy=P.y-6-b.y,d=Math.hypot(dx,dy);if(v<20||d>170)continue;const dot=(dx*vx+dy*vy)/v;if(dot<=0)continue;if(Math.abs(dx*vy-dy*vx)/v>24)continue;const tt=dot/v;if(tt<bt){bt=tt;best=b}}if(best)return Math.atan2(best.y-P.y,best.x-P.x);
 const big=o=>o&&!o.dead&&o.d&&(o.d.boss||o.d.elite||o.elite||o.d.duel||o.d.hero);let bw=null,bd=200;for(const w of WARN){const o=w.own;if(!big(o))continue;const d=Math.hypot(o.x-P.x,o.y-P.y);if(d<bd){bd=d;bw=o}}if(bw)return Math.atan2(bw.y-P.y,bw.x-P.x);
 let bo=null;bd=170;for(const e of E){if(e.spawnT>0||!big(e))continue;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<bd){bd=d;bo=e}}if(bo)return Math.atan2(bo.y-P.y,bo.x-P.x);
 const C=[0,0,0,0,0,0,0,0];let n=0;for(const e of E){if(e.dead||e.spawnT>0)continue;const dx=e.x-P.x,dy=e.y-P.y;if(Math.hypot(dx,dy)>130)continue;C[((Math.round(Math.atan2(dy,dx)/(Math.PI/4))%8)+8)%8]++;n++}if(n){let k=0;for(let i=1;i<8;i++)if(C[i]>C[k])k=i;return k*Math.PI/4}
 return P.f>0?0:Math.PI}
function dmAim(aim){""")
    # ---------- 저주: 1~2칸은 몬스터 몸에 보랏빛, 곧 터지는 칸에서만 작은 해골
    R("else if(e.poison>0)img=tintAtlas('anim','#5cff7a',.35);","else if(e.poison>0)img=tintAtlas('anim','#5cff7a',.35);else if(SAVE.cxD!=='m'&&e.cx>0&&e.cxT>G.t)img=tintAtlas('anim','#9038e0',e.cx>=2?.36:.18);")
    R("if(e.dead||e.thr||!(e.cx>=1)||(MK&&MK.e===e)||!onScreen(e.x,e.y,30))continue;const n=Math.min(2,e.cx)","if(e.dead||e.thr||!(e.cx>=(SAVE.cxD==='m'?1:2))||(MK&&MK.e===e)||!onScreen(e.x,e.y,30))continue;const n=SAVE.cxD==='m'?Math.min(2,e.cx):1")
    R("row.querySelector('button').onclick=()=>{SAVE.surge=!on;save();renderToggles()};db.appendChild(row)}","row.querySelector('button').onclick=()=>{SAVE.surge=!on;save();renderToggles()};db.appendChild(row)}{const m=SAVE.cxD==='m',row=document.createElement('div');row.className='drow';row.innerHTML=`<span>저주 표시 <small style=\"opacity:.65\">(색: 몸이 보랏빛, 곧 터질 때만 해골 · 마크: 칸마다 해골)</small></span><button style=\"min-width:64px\">${m?'마크':'색'}</button>`;row.querySelector('button').onclick=()=>{SAVE.cxD=m?'c':'m';save();renderToggles()};db.appendChild(row)}")
    # ---------- 레벨업: 창이 저절로 뜨지 않고, 포인트가 쌓이면 글로 알림
    R("if(lvP()>q0&&!G.paused){if(lvP()>=3&&state==='play'&&!G.over&&!G.test&&(performance.now()-(P.potW||0)<500||pkBusy()))P.lvPend=1;else if(lvP()>=3&&state==='play'&&!G.over&&!G.test)showLevelUp();else sfx('k_spark')}",
      "if(lvP()>q0&&!G.paused){sfx('k_spark');lvNote()}")
    R("if(P&&P.lvPend&&!pkBusy()&&lvP()>=3&&!G.paused&&state==='play'&&!G.over&&performance.now()-(P.potW||0)>=500){P.lvPend=0;showLevelUp()}","")
    R("function pkBusy(){","""function lvNote(){if(!G||G.test||G.over)return;const n=lvP();if(G.lvNn==null||n<=G.lvNn-2)G.lvNn=Math.max(3,n);if(n<G.lvNn)return;G.lvNn=n+2;let el=$('lvNote');if(!el){el=document.createElement('div');el.id='lvNote';el.style.cssText='position:fixed;z-index:40;pointer-events:none;font-size:12px;font-weight:bold;color:#ffe9a0;background:rgba(20,14,24,.82);border:1px solid #6a5530;border-radius:8px;padding:4px 8px;white-space:nowrap;transition:opacity .4s;opacity:0';document.body.appendChild(el)}
 el.textContent='스킬 포인트 '+n+'개가 쌓였어 · 레벨업 버튼을 눌러';const tm=document.querySelector('#hud .tm,#timer,#tTime')||null,r=tm&&tm.getBoundingClientRect();el.style.left='50%';el.style.transform='translateX(-50%)';el.style.top=(r&&r.height?r.bottom+6:Math.round(innerHeight*.15))+'px';el.style.opacity='1';clearTimeout(el._t);el._t=setTimeout(()=>{el.style.opacity='0'},3200)}
function pkBusy(){""")
    # ---------- 뼈 벽: 영혼 저당 버튼을 아무 쪽으로나 밀면, 가장 위험한 쪽에 알아서 선다 (민 방향은 쓰지 않음)
    R("GSW.done=1;P.chg={id:'bwall',b:$('skG'),t:0,ox:GSW.x,oy:GSW.y,aim:Math.atan2(dy,dx),bd:bwDist(dd),cx:0};return}\n const c=P.chg;if(GSW.done!==1||!c||c.id!=='bwall')return;if(dd<12)c.cx=1;else{c.cx=0;c.aim=Math.atan2(dy,dx);c.bd=bwDist(dd)}});",
      "GSW.done=1;P.chg={id:'bwall',b:$('skG'),t:0,ox:GSW.x,oy:GSW.y,aim:null,bd:null,cx:0};return}});")
    R("<small>영혼 저당 버튼을 밀면 민 방향으로 뼈 벽</small>","<small>영혼 저당 버튼을 아무 쪽으로나 밀면 가장 위험한 쪽에 뼈 벽</small>")
    R("bwall:{t:'b',n:'뼈 벽',i:'',d:'앞쪽에 나를 감싸는 아치형 뼈 벽을 세운다.","bwall:{t:'b',n:'뼈 벽',i:'',d:'영혼 저당 버튼을 아무 쪽으로나 밀면, 가장 위험한 쪽에 나를 감싸는 아치형 뼈 벽을 세운다.<br>· 날아오는 공격 → 예고 중인 큰 공격 → 보스·정예 → 적이 많은 쪽 순서로 고름")
