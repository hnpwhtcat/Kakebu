# v12.35.2: 원거리 몹 쏘는 높이(조준) 고치기 + 정예 예고 공격 강화
# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# v12.34 는 git show 143fc49:game-dev/patch.py, v12.35 는 git show e0bb477:game-dev/patch.py, v12.35.1 은 git show b3b3cd9:game-dev/patch.py
def run(s):
    R=s.rep;I=s.infn
    # 1) 원거리: 머리 높이에서 쏘면서 몸 중심 기준 각도로 쏘던 것 -> 쏘는 자리에서 같은 목표점을 향하게. 보스·영웅 일행·결투는 그대로
    R("function eShoot(e,k,ang,sp,dmg,r,life,extra){EB.push(Object.assign({k,who:e.d&&e.d.name,x:e.x,y:e.y-e.h*.4,",
      "function eShoot(e,k,ang,sp,dmg,r,life,extra){const sy=e.y-e.h*.4,D0=e.d||{};if(!D0.boss&&!D0.hero&&!D0.duel){const dd=Math.hypot(P.x-e.x,P.y-e.y);ang=Math.atan2(e.y+Math.sin(ang)*dd-sy,Math.cos(ang)*dd)}EB.push(Object.assign({k,who:e.d&&e.d.name,x:e.x,y:sy,")
    R("const a=Math.atan2(dy-4,dx),ox=e.x+e.f*8,oy=e.y-e.h*.55;","const a=Math.atan2(dy-4,dx),ox=e.x+e.f*8,oy=e.y-e.h*.55,ap=Math.atan2(P.y-4-oy,P.x-ox);")
    R("vx:Math.cos(a)*150,vy:Math.sin(a)*150,r:3,dmg:e.dmg,life:2","vx:Math.cos(ap)*150,vy:Math.sin(ap)*150,r:3,dmg:e.dmg,life:2")
    R("vx:Math.cos(a+o)*150,vy:Math.sin(a+o)*150","vx:Math.cos(ap+o)*150,vy:Math.sin(ap+o)*150")
    R("vx:Math.cos(a)*210,vy:Math.sin(a)*210,r:4","vx:Math.cos(ap)*210,vy:Math.sin(ap)*210,r:4")
    R("if(ms==='spit'){const a=Math.atan2(dy-4,dx);EB.push({k:'fire',x:e.x+e.f*6,y:e.y-e.h*.6,","if(ms==='spit'){const a=Math.atan2(P.y-4-(e.y-e.h*.6),P.x-(e.x+e.f*6));EB.push({k:'fire',x:e.x+e.f*6,y:e.y-e.h*.6,")
    R("else if(ms==='dirt'){const a=Math.atan2(dy-4,dx);EB.push({k:'dirt',x:e.x+e.f*8,y:e.y-e.h*.5,","else if(ms==='dirt'){const a=Math.atan2(P.y-4-(e.y-e.h*.5),P.x-(e.x+e.f*8));EB.push({k:'dirt',x:e.x+e.f*8,y:e.y-e.h*.5,")
    # 2) 정예: 닿는 피해가 없어진 만큼 공격 피해를 올림 (예고·준비 시간은 그대로). 출발 직후 5초 붙어 서 있으면 80~100 목표. 피하기 어려운 공격(피하기 시험에서 30 넘게 맞은 것)은 1.5배까지만
    R("  if(G&&G.t>1&&(d.elite||d.boss||h>40))FX.push({k:'spr',set:'hrift'",
      "  if(d.elite&&!d.boss&&EDM[type])e.dmg*=EDM[type];\n  if(G&&G.t>1&&(d.elite||d.boss||h>40))FX.push({k:'spr',set:'hrift'")
    R("function spawnE(type,x,y){",
      'const EDM={"kbull":1.45,"goatp":1.5,"tyrant":1.5,"lionk":2.5,"lwraith":2.5,"spiderQueen":2.5,"goblinChief":1.7,"grulokChief":1.3,"golem":1.45,"iceGolem":1.45,"lavaGolem":1.3,"orcChamp":1.1,"warden":1.9,"stalker":2.5,"sKnight":1.5,"gguard":1.05,"yeti":1.3,"ibrute":2.25,"crusher":1.1,"iknight":1.3,"ggiant":1.2,"ent":2.3,"rarch":1.5,"rqueen":1.1,"stard":2.5,"bRazak":1.25,"bKira":1.5,"bIvren":1.5,"bWalter":1.1,"bMorg":1.05,"bNeris":1.5,"butcher":1.25,"swolf":1.5};\nfunction spawnE(type,x,y){')
    # 성채 수비대로 정예가 된 일반 몹: 피해 1.25배 -> 2배
    R("if(!ED[t].elite){e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=1.25;","if(!ED[t].elite){e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=2;")
    # 3) 영혼 저당 빚: 보스·결투·영웅 일행을 때려도 빚이 줄고, 빚에도 한 방 40% 보호, 빚·독·출혈 피해를 사냥 기록에
    R("function hurtN(n,dmg,f,src){",
      "function hpLoss(n,v){if(!G||!(v>0))return;G.hlF=G.hlF||{};const a=(G.hlF[n]||0)+v,w=Math.floor(a);G.hlF[n]=a-w;if(w<1)return;G.dmgBy=G.dmgBy||{};G.dmgBy[n]=(G.dmgBy[n]||0)+w;G.dmgLog=G.dmgLog||[];const L=G.dmgLog,q=L[L.length-1];if(q&&q.n===n&&G.t-q.t<.6){q.d+=w;q.t=G.t}else{L.push({t:G.t,d:w,n,cap:0});if(L.length>40)L.shift()}}\nfunction hurtN(n,dmg,f,src){")
    R("if(P.mgT>0){P.debt=(P.debt||0)+d;P.inv=.3;",
      "if(P.mgT>0){if(d>P.maxhp*.4&&!G.test){d=Math.round(P.maxhp*.4);G.capN=(G.capN||0)+1;TX.push({x:P.x,y:P.y-36,v:'🛡️ 버텼다!',t:0,col:'#9fe0ff'})}P.debt=(P.debt||0)+d;G.mgSt=(G.mgSt||0)+d;G.mgMax=Math.max(G.mgMax||0,P.debt);P.inv=.3;")
    R("P.debt-=pay;P.mgPay=Math.max(0,(P.mgPay||0)-dt);P.hp-=pay;if(P.hp<=0){P.debt=0;P.hp=0;die()}",
      "P.debt-=pay;P.mgPay=Math.max(0,(P.mgPay||0)-dt);P.hp-=pay;G.mgHp=(G.mgHp||0)+pay;hpLoss('영혼 저당 빚',pay);if(P.hp<=0){P.debt=0;P.hp=0;G.lastBy='영혼 저당 빚';die()}")
    R("P.mgT=P.grdT||4;P.gcd=14;","P.mgT=P.grdT||4;G.mgN=(G.mgN||0)+1;P.gcd=14;")
    R("P.debt-=red;P.mgPaid=(P.mgPaid||0)+red;if(P.debt<1){P.debt=0;soulBurst()}}if(G.bpS",
      "P.debt-=red;P.mgPaid=(P.mgPaid||0)+red;G.mgK=(G.mgK||0)+red;if(P.debt<1){P.debt=0;soulBurst()}}if(G.bpS")
    R("recDmg(Math.min(dmg,Math.max(0,e.hp)),crit);e.hp-=dmg;",
      "recDmg(Math.min(dmg,Math.max(0,e.hp)),crit);if(P.debt>0&&(d.boss||d.duel||d.hero)&&dmg>0&&e.max>0){const red=Math.min(P.debt,Math.min(dmg,Math.max(0,e.hp))/e.max*P.maxhp*(d.boss?3*SV('bhp')/100:1.5));P.debt-=red;P.mgPaid=(P.mgPaid||0)+red;G.mgB=(G.mgB||0)+red;if(P.debt<1){P.debt=0;soulBurst()}}e.hp-=dmg;")
    R("P.hp-=pd;num(P.x,P.y-12,pd,'#6dff8a');","P.hp-=pd;hpLoss('독',pd);if(P.hp<=0)G.lastBy='독';num(P.x,P.y-12,pd,'#6dff8a');")
    R("P.hp-=v;num(P.x,P.y-12,v,'#ff3a3a');","P.hp-=v;hpLoss('출혈',v);if(P.hp<=0)G.lastBy='출혈';num(P.x,P.y-12,v,'#ff3a3a');")
    R("+' | 큰 한 방 '+(G.capN||0));",
      "+' | 큰 한 방 '+(G.capN||0));if(G.mgN)L.push('영혼 저당: 사용 '+G.mgN+' | 쌓은 빚 '+n(G.mgSt||0)+' | 처치로 갚음 '+n(G.mgK||0)+' | 보스·결투 때려 갚음 '+n(G.mgB||0)+' | 체력으로 냄 '+n(G.mgHp||0)+' | 가장 큰 빚 '+n(G.mgMax||0));")
