# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.39 판은 'v12.39: 몹 개성 패턴'. c39/v39.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.40 (HAN 01-01 19:06~19:18): 정면 승부 · 등 노리기 · 폭탄 고블린
    J=open(D+'/c40/v40.js').read().replace('__BG40__',open(D+'/art40/bg40.json').read())
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    R("fr[6]===24?ASSET.ln37:","fr[6]===25?ASSET.bg40:fr[6]===24?ASSET.ln37:",5)
    R("e.sp=e.sp0*m;e.dmg=e.dmg0*dm;e.w39D=e.w39S=1}wd39(e);","e.sp=e.sp0*m;e.dmg=e.dmg0*dm;e.w39D=e.w39S=1}wd39(e);bk40Pre(e);")
    R("updEnemies(dt);op39Upd();","updEnemies(dt);op39Upd();ex40(dt);bg40Upd(dt);")
    R("{const r6=aiN6(e,D,dt,d,dx,dy,ux,uy,sp,[vx,vy]);if(r6){vx=r6[0];vy=r6[1]}}","{const r6=aiN6(e,D,dt,d,dx,dy,ux,uy,sp,[vx,vy]);if(r6){vx=r6[0];vy=r6[1]}}{const r7=aiN7(e,D,dt,d,dx,dy,ux,uy,sp,[vx,vy]);if(r7){vx=r7[0];vy=r7[1]}}")
    R("drawThunderTop(cx,cy);","drawThunderTop(cx,cy);bg40Draw(cx,cy);")
    R("const L={prairie:['pOrc','pShaman'],","const L={prairie:['pOrc','pShaman','pBomb'],")
    R(" else if(k==='pShaman'){"," else if(k==='pBomb'){p39Mk('pBomb',S.x,S.y);if(Math.random()<.5)p39Mk('pBomb',S.x+22,S.y+8)}\n else if(k==='pShaman'){")
    # 등 공격 +30% (보스 +15%), 숫자 색만 다르게 · 방패병 뒤 1.25는 이걸로 대신
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){const h39=e&&!e.dead?e.hp:0,s39=SRC;","function hitE(e,dmg,sx,sy,kb,melee,crit){const h39=e&&!e.dead?e.hp:0,s39=SRC;let b40=0;if(e&&!e.dead&&e.d&&bk40Src(s39)){if(SRC!=='dash'&&SRC!=='atk')bg40Near(e.x,e.y,26);if(bk40Ok(e)&&bk40Back(e)){b40=1;dmg*=e.d.boss?1.15:1.3;G.bk40=1;if(!crit)G.numCol='#ffb070';G.bkN=(G.bkN||0)+1}}const r35x=hitE1(e,dmg,sx,sy,kb,melee,crit,h39,s39);if(b40){G.bk40=0;G.numCol=null}return r35x}function hitE1(e,dmg,sx,sy,kb,melee,crit,h39,s39){")
    R("}else dmg*=1.25}}if(e&&G){e.hbT=G.t;","}else if(!G.bk40)dmg*=1.25}}if(e&&G){e.hbT=G.t;")
    R("const range=W.range*(P.weapon==='bow'?1:P.reach)*(dk3?1.2:1);","const range=W.range*(P.weapon==='bow'?1:P.reach)*(dk3?1.2:1);")
    R(" if(tg)P.f=tg.x<P.x?-1:1;"," if(tg)P.f=tg.x<P.x?-1:1;if(P.weapon!=='bow')bg40Arc(ang,range);")
    R("function startDash(){","function startDash(){P.dsx40=P.x;P.dsy40=P.y;")
    R("companion:'🤝 동료',","companion:'🤝 동료',bomb:'💣 되받은 폭탄',")
    R("if(P.dashInv>0&&!P.dead&&!G.over&&!(P.inv>0)&&!(P.revT>0)&&G.t>(P.pdCd||0))pDodge();","if(P.dashInv>0&&!P.dead&&!G.over&&!(P.inv>0)&&!(P.revT>0)&&G.t>(P.pdCd||0)&&!(P.cl40T>G.t-.4))pDodge();")
    R("const VER='v12.39';","const VER='v12.40';")
    R('PATCH=[\n {v:"v12.39",','PATCH=[\n {v:"v12.40",items:["⚔️ 정면 승부: 적이 달려들 때 그쪽으로 대시해서 부딪히면 막아냄 · 적은 튕겨 나가 2초 기절 (정예 1.2초, 보스는 빈틈) · 옆으로 대시하면 지금처럼 완벽 회피", "🔙 등 노리기: 등 뒤로 넘어가면 적이 잠깐 못 돌아봄 (보통 0.5초, 덩치 0.8초, 정예·보스 0.4초) · 등을 치면 +30% (보스 +15%), 숫자 색이 다름", "💣 초원 폭탄 고블린: 떨어져서 폭탄을 던짐 · 붉은 원이 뜨고 1초 뒤 폭발 · 터지기 전에 때리면 던진 놈에게 되돌아감"]},\n {v:"v12.39",')
