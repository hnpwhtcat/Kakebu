# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.37.3 판은 'v12.37.3: hitting elites'. v12.37.2 판은 'v12.37.2: duel'. v12.37.1 판은 'v12.37.1: joystick'. v12.37 판은 git log -- game-dev/patch.py ('v12.37: ...'). c37/v37.js, art37/ 도 그때 게임에 들어감.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.38 (HAN 01-01 15:38 "일단 이번거 다 갱신하자. 올려."). 새 코드 c38/v38.js
    J=open(D+'/c38/v38.js').read().replace('__IB38__',open(D+'/art38/ib38.json').read())
    R("const SNDG=[","\n"+J+"\nconst SNDG=[")
    # 1. 큰 적: 내 공격이 맞는 반경 = 그림 폭 절반의 85% (적의 공격 거리·밀어내기·벽 충돌은 예전 반경 e.r0)
    R("e.r=(e.r||8)*1.25;e.bsc=1.25}","e.r=(e.r||8)*1.25;e.bsc=1.25}\n  {const BIGR={lionk:1,lwraith:1,kbull:1,kking:1,baal:1,lavaGolem:1,bargul:1,ggiant:1,spiderQueen:1,ibrute:1,idrake:1,crusher:1,yeti:1};if(BIGR[type]&&e.w*.425>e.r){e.r0=e.r;e.r=e.w*.425}}")
    R("e._er=Math.max(e.r,s*w)","e._er=Math.max(e.r0||e.r,s*w)")
    R("e._sr=Math.max(e.r,fr?Math.min(20,fr[2]/AHD*(e.d.sc||1)*.3):e.r)","e._sr=Math.max(e.r0||e.r,fr?Math.min(20,fr[2]/AHD*(e.d.sc||1)*.3):e.r0||e.r)")
    R("mn=(e.r||6)+5;","mn=(e.r0||e.r||6)+5;")
    n0=len(re.findall(r'obstPush\((\w+),e\.r(\|\|6)?\)',s.t));assert n0==16,n0
    s.t=re.sub(r'obstPush\((\w+),e\.r(\|\|6)?\)',lambda m:'obstPush(%s,(e.r0||e.r%s))'%(m.group(1),m.group(2) or ''),s.t)
    # 2. 소의 왕국: 황제 체력 2600 → 4700, 내려찍기 간격 2.1 → 1.5초 (절반 아래 1.5 → 1.1), 들소 떼 11 → 8초. 소 수는 그대로
    R("['kking','젖소의 황제',0,92,'heavy',2600,","['kking','젖소의 황제',0,92,'heavy',4700,")
    R("if(e.kt>=2.05){e.act=null;e.a1=rg?1.5:2.1}","if(e.kt>=2.05){e.act=null;e.a1=rg?1.1:1.5}")
    R("if(C.t>=C.hb&&C.t<CKT-3){C.hb+=11;","if(C.t>=C.hb&&C.t<CKT-3){C.hb+=8;")
    # 3. 소의 왕국에서 바닥 이펙트가 안 사라지던 것
    R("if(CK)ckUpd(dt);else if((updXF(dt),","if(CK){updXF(dt);updFlC(dt);updOil(dt);ckUpd(dt)}else if((updXF(dt),")
    R("function ckClear(){for(const w of [WARN,GAS,SPK,THR,STARS,BEAMS,GWELL,ROOTS,RIFTS])w.length=0;","function ckClear(){for(const w of [WARN,GAS,SPK,THR,STARS,BEAMS,GWELL,ROOTS,RIFTS])w.length=0;XF=[];OIL=[];")
    # 4. 화면 시계: 소의 왕국·모닥불에서도 안 멈추게 (표시만 G.t)
    R(":'왕국'):fmt(G.mrt||0));",":'왕국'):fmt(G.t||0));")
    # 5. 혹한의 질주 → 서리 폭발 (얼음 지역: 화염 폭발). 대시 두 번마다 끝난 자리에서
    t=s.t;a=t.find('function frDash(an)');b=t.find('/* 수확 조준선',a);assert a>0 and b>a
    s.t=t[:a]+"function frDash(an){if(!(P.subs.frost>0)||P.angel>0)return;P.frN=(P.frN||0)+1;P.frD=P.frN%2===0?1:null}\nfunction frDashUpd(){}\nfunction frDashEnd(){const g=P.frD;P.frD=null;if(g)frBurst(P.x,P.y)}\n"+t[b:]
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){const r35=hitE0(e,dmg,sx,sy,kb,melee,crit);","function hitE(e,dmg,sx,sy,kb,melee,crit){const r35=hitE0(e,dmg,sx,sy,kb,melee,crit);if(e&&e.frSh)frShatter(e,sx,sy);")
    R("drawBW(cx,cy);hvDrawU();pfDrawU();","drawBW(cx,cy);hvDrawU();frbDraw();pfDrawU();")
    R("frost:{cd:[8,7.5,7,6.5,6],m:[1,1.2,1.45,1.7,2],fz:[1,1.1,1.2,1.4,1.6]},","frost:{m:[1,1.2,1.45,1.7,2],fz:[1,1.1,1.2,1.4,1.6]},")
    R("case 'frost':if(G&&G.map==='ice')return `🔥 얼음 지역 전용 · ${V.cd[i]}초마다 대시에 발동 · 경로 피해 ${pc(V.m[i])} · 불씨 길 2초 (밟은 적이 탐)`;return `${V.cd[i]}초마다 대시에 발동 · 경로 피해 ${pc(V.m[i])} · 얼림 ${V.fz[i]}초`;",
      "case 'frost':if(G&&G.map==='ice')return `🔥 얼음 지역 전용 · 대시 두 번마다 · 폭발 피해 ${pc(V.m[i])} · 화상 3초 ${pc(V.m[i]*.6)}`;return `대시 두 번마다 · 폭발 피해 ${pc(V.m[i])} · 얼림 ${V.fz[i]}초 · 얼음 깨기 ${pc(V.m[i]*.6)}`;")
    R("frost:{t:'a',n:'혹한의 질주',i:'❄️',d:'대시가 얼음 위를 미끄러지듯 나가며 지나간 길을 얼린다.<br>· 길 위의 적에게 피해를 주고 얼림 (정예 절반 · 보스는 감속)<br>· 지나간 자리에 잠시 얼음 길 (밟은 적이 느려짐)<br>· 쿨타임이 돌아온 다음 대시에 저절로 발동'}",
      "frost:{t:'a',n:'서리 폭발',i:'❄️',d:'대시를 두 번 할 때마다, 대시가 끝난 자리에서 얼음이 크게 터진다.<br>· 둘레의 적에게 피해를 주고 얼림 (정예 절반 · 보스는 감속)<br>· 얼어붙은 적을 다음에 때리면 얼음이 깨지며 추가 피해'}")
    R("{n:'화염 질주',i:ico(41),d:'대시가 불길을 두르고 나간다 (얼음 지역에서 혹한의 질주가 바뀜).<br>· 지나간 길의 적에게 피해<br>· 지나간 자리에 불씨가 남아 밟은 적이 탐<br>· 쿨타임이 돌아온 다음 대시에 저절로 발동'}",
      "{n:'화염 폭발',i:ico(41),d:'대시를 두 번 할 때마다, 대시가 끝난 자리에서 불길이 크게 터진다 (얼음 지역에서 서리 폭발이 바뀜).<br>· 둘레의 적에게 피해를 주고 불태움'}")
    R("P.subs.frost?'혹한의 질주 → 화염 질주':''","P.subs.frost?'서리 폭발 → 화염 폭발':''")
    R("const VER='v12.37.3';","const VER='v12.38';")
    R(' {v:"v12.37.3",items:[',' {v:"v12.38",items:["❄️ 혹한의 질주 → 서리 폭발: 대시를 두 번 할 때마다 끝난 자리에서 얼음이 크게 터져 둘레의 적을 얼림 · 얼어붙은 적을 다음에 때리면 얼음이 깨지며 추가 피해 (얼음 지역은 화염 폭발, 불태움)", "🎯 큰 적(사자왕·바알·황제·거인·거미 여왕 등)은 그림 크기만큼 내 공격이 맞음 · 적의 공격 거리는 그대로", "🐄 소의 왕국: 젖소의 황제 체력 4700, 내려찍기가 더 잦음 · 들소 떼가 더 자주 옴 (소 수는 그대로)", "🛠️ 고침: 소의 왕국에서 바닥 이펙트가 사라지지 않던 것 · 화면 시계가 소의 왕국·모닥불에서 멈추던 것"]},\n {v:"v12.37.3",items:[')
