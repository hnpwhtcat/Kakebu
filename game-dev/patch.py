# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.40 판은 'v12.40: 정면 승부'. c40/v40.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.41 (HAN 01-01 19:23~19:53): 연속 처치 · 빈틈 채우기 · 아가리/수확 번갈아
    J=open(D+'/c41/v41.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    R("const nw=G.t;P.comboN=nw-(P.lastKill||-9)<3?(P.comboN||0)+1:1;P.lastKill=nw;G.maxCombo=Math.max(G.maxCombo||0,P.comboN);if(!e.noxp)awkGain(d.boss?40:e.cLead?15:d.elite?8:1)","cb41Kill(e);if(!e.noxp)awkGain(d.boss?40:e.cLead?15:d.elite?8:(e.tr39||e.p39)?2:1)")
    R("function endDK(){P.dkT=0;P.dkFx={t:0,rev:1};P.comboN=0;","function endDK(){P.dkT=0;P.dkFx={t:0,rev:1};P.comboN=Math.floor(cbQ()/2);P.lastKill=G.t;")
    R("const on=(P.comboN||0)>=3&&G.t-(P.lastKill||-9)<3;","const on=(P.comboN||0)>=3;")
    R("cb.style.color=P.comboN>=30?'#ff6a4a':P.comboN>=10?'#ffb840':'#ffe9a0';","cb.style.color=P.comboN>=20?'#ff4a3a':P.comboN>=10?'#ffb840':'#ffe9a0';")
    R("P.pa=atk*(1+.02*wLv())","P.pa=(1+.005*cbQ())*atk*(1+.02*wLv())")
    R("P.ma=atk*(1+.02*wLv())","P.ma=(1+.005*cbQ())*atk*(1+.02*wLv())")
    R("P.aspd=(1-.04*k('aspd'))/(1+LVST.aspd*LQ);","P.aspd=(1-.04*k('aspd'))/(1+LVST.aspd*LQ)/(1+.01*cbQ());")
    R("P.spd=54*spd*(1+.01*fLv('spd'));","P.spd=54*spd*(1+.01*fLv('spd'))*(1+.01*cbQ());")
    R("{const so=src||P.ebO||null;P.hbE=so;","{cb41Hit();const so=src||P.ebO||null;P.hbE=so;")
    R("updEnemies(dt);op39Upd();ex40(dt);bg40Upd(dt);","updEnemies(dt);op39Upd();ex40(dt);bg40Upd(dt);cb41Tick();pk41();sk41Tick();")
    R("'초 | 최고 콤보 '+(G.maxCombo||0)+''","'초 | 최고 콤보 '+(G.maxCombo||0)+' · 평균 콤보 '+(G.cbK?(G.cbS/G.cbK).toFixed(1):0)+''")
    R("function nCap(){return lateOn()?8:10}","function nCap(){return lateOn()?(elCnt()>=2?8:10):13}")
    R("let type=wpick39(mapWaves()[min]);","const xw=nCnt()>=(lateOn()?8:10);let type=xw?wpk41(mapWaves()[min]):wpick39(mapWaves()[min]);")
    R("if(w){w.og='i';tr39(w)}}if(n>1)G.spawnAcc-=n*.2}","if(w){w.og='i';if(xw)wk41(w);else tr39(w)}}if(n>1)G.spawnAcc-=n*.2}")
    R("if(!(G.h39T>0))G.h39T=G.t+90;if(G.t<G.h39T)return;G.h39T=G.t+rand(85,100);","if(!(G.h39T>0))G.h39T=G.t+70;if(G.t<G.h39T)return;G.h39T=G.t+rand(65,75);")
    R("if(t==='a'&&na>=5||t==='s'&&ns>=6||t==='b'&&(nb>=4||","if(id===sk41B())continue;if(t==='a'&&na>=5||t==='s'&&ns>=6||t==='b'&&(nb>=4||")
    R("if(S.t==='a'&&na>=5||S.t==='b'&&(nb>=4||","if(id===sk41B())return false;if(S.t==='a'&&na>=5||S.t==='b'&&(nb>=4||")
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){const h39=e&&!e.dead?e.hp:0,s39=SRC;","function hitE(e,dmg,sx,sy,kb,melee,crit){const h39=e&&!e.dead?e.hp:0,s39=SRC;if(e&&e.d&&!e.dead&&(e.d.boss||e.d.duel||e.d.hero))P.cbBoss=G.t;")
    R("const VER='v12.40';","const VER='v12.41';")
    R('PATCH=[\n {v:"v12.40",','PATCH=[\n {v:"v12.41",items:["🔥 연속 처치: 콤보 하나당 공격력 +0.5% · 공격 속도 +1% · 이동 속도 +1% (20콤보까지, 최대 +10% / +20% / +20%) · 처형은 +2", "⏳ 콤보는 5초 안에 이으면 유지, 놓치면 절반씩 · 맞으면 -1 · 보스를 때리는 동안은 안 끊김 · 변신이 끝나도 절반 남음 · 20이면 숫자가 붉게", "💀 특징 있는 몹은 죽음 게이지가 2배로 참", "👥 빈틈 채우기: 화면 몹 13마리(후반 10), 늘어난 만큼은 약한 잡몹 · 주변이 비면 가는 쪽에서 작은 무리가 바로 나옴 · 잡몹 떼는 70초마다", "👄 원혼의 아가리와 수확은 판마다 번갈아 나옴"]},\n {v:"v12.40",')
