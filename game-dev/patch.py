# v12.35.3: 데스 풀 2타 큰 몹, 저주 폭발 절반, 지배 보스 끊기, 후반 몹 정리
# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# v12.35 는 git show e0bb477:game-dev/patch.py, v12.35.1 은 b3b3cd9, v12.35.2 는 git show 4f577db:game-dev/patch.py
LATE=dict(sp=.3,hp=.4,dm=.25,xg=.9,pk=1.0,ps=.3)
def run(s):
    R=s.rep;I=s.infn
    # 1) 데스 풀 2타: 주인공보다 큰 몹(화면 높이 50 넘음)은 안 들고 제자리. 던진 몹이 떨어질 때 같은 피해 + 움찔. 큰 몹만 모였으면 그 자리에서 터짐. 가만히 있으면 큰 몹 쪽으로 던짐
    R("const g=C.g,L=g.members.filter(e=>!e.dead&&!e.d.boss&&!e.air&&Math.hypot(e.x-g.tx,e.y-g.ty)<60);if(!L.length){P.dpC=null;return}P.dpC=null;const c0=P.moving?Math.atan2(P.ay,P.ax):Math.atan2(g.ty-P.y-8,g.tx-P.x)",
      "const g=C.g,L0=g.members.filter(e=>!e.dead&&!e.d.boss&&!e.air&&Math.hypot(e.x-g.tx,e.y-g.ty)<60);if(!L0.length){P.dpC=null;return}P.dpC=null;const L=L0.filter(e=>!dpBig(e)),BG=L0.filter(dpBig);let bx=0,by=0;for(const e of BG){bx+=e.x/BG.length;by+=e.y/BG.length}const bA=BG.length>0&&!P.moving&&Math.hypot(bx-P.x,by-P.y)<120;const c0=P.moving?Math.atan2(P.ay,P.ax):bA?Math.atan2(by-P.y-8,bx-P.x):Math.atan2(g.ty-P.y-8,g.tx-P.x)")
    R("const q={x:P.x+c*66,y:P.y+8+sn*52};","const q=(BG.length&&(!L.length||bA))?{x:bx,y:by}:{x:P.x+c*66,y:P.y+8+sn*52};")
    R("dmg:g.cc[1]*fam2(),l:g.cc[2],L:L.map(","dmg:g.cc[1]*fam2(),l:g.cc[2],B:BG,L:L.map(")
    R("function dpNext(){","const dpBig=e=>e.h>50;\nfunction dpNext(){")
    R(" if(!T.hit)for(const o of T.L){const e=o.e;if(e.dead)continue;e.act=null;",
      " if(!T.hit&&T.B)for(const e of T.B){if(e.dead)continue;e.act=null;e.stunT=Math.max(e.stunT||0,.3);e.kx=e.ky=0}\n if(!T.hit)for(const o of T.L){const e=o.e;if(e.dead)continue;e.act=null;")
    R("  for(const e of E){if(e.dead||set.has(e)||e.spawnT>0||e.air||e.bur)continue;if(Math.hypot(e.x-X,(e.y-Y)*1.3)<R+e.r){(SRC='dpull',hitE)(e,T.dmg*.5*bfac(e),X,Y,90)",
      "  if(T.B)for(const e of T.B){set.add(e);if(e.dead)continue;(SRC='dpull',hitE)(e,T.dmg*wall*bfac(e),X,Y,0);n++;if(!e.dead){e.stunT=Math.max(e.stunT||0,.5);e.hitT=.3;FX.push({k:'star',x:e.x,y:e.y-e.h*.55,t:0,life:.2,s:9,col:'#ffe0a0'})}}\n  for(const e of E){if(e.dead||set.has(e)||e.spawnT>0||e.air||e.bur)continue;if(Math.hypot(e.x-X,(e.y-Y)*1.3)<R+e.r){(SRC='dpull',hitE)(e,T.dmg*.5*bfac(e),X,Y,90)")
    R("· 데스나이트: <b>한 번 더 누르면 붙잡은 적을 앞으로 내던짐 (피해 2배, 깔린 적은 절반)</b> · 이동 방향으로 던짐 · 바위에 던지면 피해 +30%'}",
      "· 데스나이트: <b>한 번 더 누르면 붙잡은 적을 앞으로 내던짐 (피해 2배, 깔린 적은 절반)</b> · 이동 방향으로 던짐 · 바위에 던지면 피해 +30%<br>· 나보다 큰 적은 들지 못하고 제자리에서 같은 피해 · 가만히 있으면 큰 적 쪽으로 던짐<br>· 지배가 주력이면: 보스가 큰 기술을 준비할 때 맞히면 끊고 3초 무방비 (받는 피해 +50%)'}")
    # 2) 저주 폭발: 저주가 주력이 아니면 절반 (주력이 정해지기 전에도 절반)
    R("if(!e.dead)(SRC='cburst',hitE)(e,(b+e.max*(e.d.boss?.015:e.d.elite||e.elite?.08:.2))*(e.d.boss?.6:1),X,Y,0);",
      "if(!e.dead)(SRC='cburst',hitE)(e,(b+e.max*(e.d.boss?.015:e.d.elite||e.elite?.08:.2))*(e.d.boss?.6:1)*cbK(),X,Y,0);")
    R("(SRC='cburst',hitE)(o,b*.4*bfac(o),X,Y,0)","(SRC='cburst',hitE)(o,b*.4*bfac(o)*cbK(),X,Y,0)")
    R("function crsUpd(dt){","const cbK=()=>P.main==='x'?1:.5;\nfunction crsUpd(dt){")
    # 3) 지배 보스 끊기: 포효·데스 풀이 보스의 큰 기술 준비를 끊음 -> 3초 무방비(+50%), 그 뒤 12초 못 끊음
    R("function hitE0(e,dmg,sx,sy,kb,melee,crit){",
      "function bossBrk(e){if(P.main!=='c'||e.illu||e.hide||e.being||e.spawnT>0||(e.brkCd||0)>G.t)return;const hv=e.hv&&!e.hv.hit,bw=e.bwOn&&e.act&&!e.hitDone;if(!hv&&!bw)return;\n if(hv){if(e.hv.w)e.hv.w.t=99;e.hv=null;e.hvCd=rand(6,9)}if(bw){e.bwOn=0;if(e.bwW)e.bwW.t=99;e.bwW=null;e.bw=null}e.act=null;e.at=0;e.hitDone=true;e.wu=0;e.stunT=Math.max(e.stunT||0,3);e.brkT=G.t+3;e.brkCd=G.t+15;e.hitT=.4;G.brkN=(G.brkN||0)+1;\n TX.push({x:e.x,y:e.y-e.h-10,v:'무너졌다!',t:0,col:'#8fc4ff',crit:true});ring(e.x,e.y,4,e.r+30,'#8fc4ff',.45,3);hsAdd(.1);addShake(4,.25);sfx('crit');rlEv('보스 끊기 → '+e.d.name)}\nfunction hitE0(e,dmg,sx,sy,kb,melee,crit){if(e&&!e.dead&&e.d&&e.d.boss){if(SRC==='roar'||SRC==='dpull')bossBrk(e);if(e.brkT>G.t)dmg*=1.5}")
    R("if(e.stunT>0){e.stunT-=dt;kbSlide(e,dt,1);continue}",
      "if(e.stunT>0){e.stunT-=dt;if(e.brkT>G.t&&Math.random()<dt*7)FX.push({k:'star',x:e.x+rand(-e.r,e.r),y:e.y-e.h*.95+rand(-4,4),t:0,life:.3,s:5,col:'#ffe27a'});kbSlide(e,dt,1);continue}")
    R("' | 대지의 핵 '+(R.core||0));","' | 대지의 핵 '+(R.core||0)+(G.brkN?' | 보스 끊기 '+G.brkN:''));")
    R("· 보스: 3초 위축 (공격력 -30%)<br>","· 보스: 3초 위축 (공격력 -30%)<br>· 지배가 주력이면: 보스가 큰 기술을 준비할 때 맞히면 끊고 3초 무방비 (받는 피해 +50%)<br>")
    # 4) 후반 몹 정리 (lateK: 진행 5분~10분 동안 0->1)
    R("function spawn(dt){if(G.test||(BF&&BF.rest>0))return;",
      "function nwOk(n){if((G.nwT||0)>G.t||nCnt()+n>17)return false;G.nwT=G.t+2.5;return true}\nfunction nCnt(){let n=0;for(const e of E)if(!e.dead&&!e.d.elite&&!e.elite&&!e.d.boss&&!e.noxp&&!e.undead&&!e.minion&&!e.fort&&!e.hd&&!e.d.herald&&!e.d.bounty&&!e.d.hero&&!e.d.duel&&!e.illu&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&Math.abs(e.x-P.x)<VW*.85&&Math.abs(e.y-P.y)<VH*.85)n++;return n}\nfunction spawn(dt){if(G.test||(BF&&BF.rest>0))return;if(nCnt()>=15)return;")
    R("let rate=(1.1+dT()/60*.7)*G.diff.sp*.65*.45*DN/100*.2*densK()*MCH[G.map].n*mapQ(G.map,min).n;",
      "let rate=(1.1+dT()/60*.7)*G.diff.sp*.65*.45*DN/100*.2*densK()*MCH[G.map].n*mapQ(G.map,min).n*(1-%s*lateK());"%LATE['sp'])
    R("const want=(G.boss&&!G.boss.dead)?0:G.mt<120?4:G.mt<300?5:6;","const want=(G.boss&&!G.boss.dead)?0:G.mt<120?4:G.mt<300?5:Math.round(6-%s*lateK());"%LATE['pk'])
    R("if(K.sn>=1){K.sn=0;K.pat=null;packWake(K)}","if(K.sn>=1&&nwOk(E.filter(o=>!o.dead&&o.pk===K.id).length)){K.sn=0;K.pat=null;packWake(K)}")
    R("  if(d.elite&&!d.boss&&EDM[type])e.dmg*=EDM[type];",
      "  if(d.elite&&!d.boss&&EDM[type])e.dmg*=EDM[type];\n  {const lk=G&&!G.test?lateK():0;if(lk>0&&!d.elite&&!d.boss&&!d.herald&&!d.bounty&&!d.duel&&!d.hero){e.hp*=1+%s*lk;e.max=e.hp;e.dmg*=1+%s*lk;e.lkG=1+%s*lk}}"%(LATE['hp'],LATE['dm'],LATE['xg']))
    R("if(d.elite&&!d.boss&&!G.noTr&&G.t>1)rollTraits(e);if(BM&&!CK)bmE(e);E.push(e);return e;",
      "if(d.elite&&!d.boss&&!G.noTr&&G.t>1)rollTraits(e);if(BM&&!CK)bmE(e);if(e.lkG)e.xpm=(e.xpm||1)*e.lkG;E.push(e);return e;")
    R("let v=.6+.25*(d.xp||1);v*=e.mg||1;","let v=.6+.25*(d.xp||1);v*=(e.mg||1)*(e.lkG||1);")
    R("if(G.cSn[c]>=1){G.cSn[c]=0;wakeCamp(+c)}","if(G.cSn[c]>=1&&nwOk(E.filter(o=>!o.dead&&o.camp===+c).length)){G.cSn[c]=0;wakeCamp(+c)}")
    R("n=Math.max(2,Math.round((rand(3,5)+tm*3+far*.7)*densK()*MCH[G.map].n*PKSZ()));","n=Math.max(2,Math.round((rand(3,5)+tm*3+far*.7)*densK()*MCH[G.map].n*PKSZ()*(1-%s*lateK())));"%LATE['ps'])
    # 데스 풀 1타: 보스를 끌어당기는 순간 바로 끊기 (피해는 0.18초 뒤라 그 사이 준비가 끝날 수 있어서)
    R("for(const e of es){if(e.d.boss){e.dsT=","for(const e of es){if(e.d.boss){bossBrk(e);e.dsT=")
    R("const SP=ringPos(),SN=ri(3,5);for(let sc=0,gd=0;sc<SN&&gd<5;gd++){","const SP=ringPos(),SN=Math.min(ri(3,5),15-nCnt());for(let sc=0,gd=0;sc<SN&&gd<5;gd++){")
    # 5) 글 정리: 주인공 모습 설명 삭제(HAN), 버티기 -> 영혼 저당
    R("<br><small>${{f:'이 빠진 대검',c:'룬이 새겨진 검과 긴 망토',x:'후드를 쓴 사신의 모습'}[k]} · 다른 계열은 2개까지</small>","<br><small>다른 계열은 2개까지</small>")
    R("guard:['방어',()=>`마나 ${MPC.guard} · 4초간 받는 피해 -50% · 이동 속도 절반 · 재사용 25초`]",
      "guard:['영혼 저당',()=>`마나 20 · 재사용 14초<br>${(P.grdT||4).toFixed(1)}초 동안 받는 피해가 빚으로 쌓이고, 끝나면 2초에 걸쳐 체력에서 깎임<br>빚 줄이기: 적 처치(정예는 3배) · 보스·결투 상대 때리기 · 다 갚으면 영혼 폭발<br>빚에도 한 방 40% 보호 · 버튼을 아무 쪽으로나 밀면 뼈 벽`]")
    R("guard:'🛡️ 버티기 반격'","guard:'🛡️ 막기·영혼 폭발'")
