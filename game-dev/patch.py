# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.36.3 판은 git log -- game-dev/patch.py ('game-dev: v12.36.3 sources').
# v12.37 (HAN 01-01 "낙뢰 떨어질때 멈춤 빼고는 다 넣고 만들자"): 스킬 배치 · 조준 · 얼음맵 초반 · 몹 크기 · 창술사 새 그림 · 타격감. 새 코드는 c37/v37.js
import os,json
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    J=open(D+'/c37/v37.js').read()
    LN=D+'/art37/ln37.json'
    if os.path.exists(LN):J=J.replace('__LN37__',open(LN).read())
    J=J.replace('__PF37__',open(D+'/art37/pf37.json').read())
    R("const SNDG=[","\n"+J+"\nconst SNDG=[")

    # ===== 1. 스킬 배치 (HAN 12-31 22:33 "응, 확정") =====
    # 파괴 그대로 (플레임·돌격 / 낙뢰·시체 폭발·버그베어)
    # 지배: 데스 풀·포효·저주받은 창 / 심연의 손·혹한의 질주(자동)·뼈가시 갑옷(저주에서 옴)
    # 저주: 안개·아가리|수확 / 숨결·영혼 포식·망자의 길
    R("frost:{t:'b',n:'혹한의 질주',i:'❄️',d:'얼음 위를 미끄러지듯 멀리 질주한다.<br>· 지나간 길의 적에게 피해를 주고 얼림 (정예 절반 · 보스는 감속)<br>· 길게 눌러 모으면 화면 반대편까지 · 지나간 자리에 얼음 길'},",
      "frost:{t:'a',n:'혹한의 질주',i:'❄️',d:'대시가 얼음 위를 미끄러지듯 나가며 지나간 길을 얼린다.<br>· 길 위의 적에게 피해를 주고 얼림 (정예 절반 · 보스는 감속)<br>· 지나간 자리에 잠시 얼음 길 (밟은 적이 느려짐)<br>· 쿨타임이 돌아온 다음 대시에 저절로 발동'},")
    R("{n:'화염 질주',i:ico(41),d:'불길을 두르고 멀리 질주한다 (얼음 지역에서 혹한의 질주가 바뀜).<br>· 지나간 길의 적에게 피해<br>· 지나간 자리에 불씨가 남아 밟은 적이 탐'}",
      "{n:'화염 질주',i:ico(41),d:'대시가 불길을 두르고 나간다 (얼음 지역에서 혹한의 질주가 바뀜).<br>· 지나간 길의 적에게 피해<br>· 지나간 자리에 불씨가 남아 밟은 적이 탐<br>· 쿨타임이 돌아온 다음 대시에 저절로 발동'}")
    # 예전 버튼(쿨 16~11초, 피해 350~700%)의 절반쯤: 쿨 8~6초, 피해 100~200% (시간당 약 55%)
    R("frost:{cd:[16,15,14,12.5,11],m:[3.5,4.2,5,5.9,7],fz:[1,1.1,1.2,1.4,1.6]},","frost:{cd:[8,7.5,7,6.5,6],m:[1,1.2,1.45,1.7,2],fz:[1,1.1,1.2,1.4,1.6]},")
    R("case 'frost':if(G&&G.map==='ice')return `🔥 얼음 지역 전용 · 마나 30 · 쿨타임 ${V.cd[i]}초 · 경로 피해 ${pc(V.m[i])} · 불씨 길 2초 (밟은 적이 탐)`;return `마나 30 · 쿨타임 ${V.cd[i]}초 · 경로 피해 ${pc(V.m[i])} · 얼림 ${V.fz[i]}초`;",
      "case 'frost':if(G&&G.map==='ice')return `🔥 얼음 지역 전용 · ${V.cd[i]}초마다 대시에 발동 · 경로 피해 ${pc(V.m[i])} · 불씨 길 2초 (밟은 적이 탐)`;return `${V.cd[i]}초마다 대시에 발동 · 경로 피해 ${pc(V.m[i])} · 얼림 ${V.fz[i]}초`;")
    R("frost:{max:1,k:.4,cd:'s12cd'},","")
    R("frost:'이동',","")
    R(" addShake(1.5,.08);sfx('slash');sfx('k_dust')}"," addShake(1.5,.08);sfx('slash');sfx('k_dust');frDash(an)}")
    R("  if(P.dashT<=0)endDash();\n","  if(P.frD)frDashUpd();if(P.dashT<=0)endDash();\n")
    R("function endDash(){","function endDash(){if(P.frD)frDashEnd();")
    # 뼈가시 갑옷: 저주 → 지배. 찌른 적을 저주 대신 느리게
    R("bspike:'x',devour","bspike:'c',devour")
    R("CXV={dpull:1,roar:1,piercespear:1,grasp:1,frost:1,rmark:2,curse:1,bspike:1,devour:1};","CXV={dpull:1,roar:1,piercespear:1,grasp:1,frost:1,rmark:2,curse:1,devour:1};")
    R("if(e.hp<=0)kill(e);else if(CXV[SRC]","if(e.hp<=0)kill(e);else if(SRC==='bspike'){e.cslT=Math.max(e.cslT||0,G.t+1.2);e.cslS=Math.max(e.cslS||0,.4)}else if(CXV[SRC]")
    R("bspike:{t:'a',n:'뼈가시 갑옷',i:'🦴',d:'맞을 때마다 뼈가시가 튀어나와 주변 적을 찌르고 쌓인다 · 저주 1칸<br>","bspike:{t:'a',n:'뼈가시 갑옷',i:'🦴',d:'맞을 때마다 뼈가시가 튀어나와 주변 적을 찌르고 쌓인다 · 찔린 적은 1.2초 느려짐<br>")
    # 아가리와 수확: 같은 그룹 (한 판에 하나만)
    R("maw:'삼키기',scythe:'낫'}","maw:'저주 일격',scythe:'저주 일격'}")
    R("· 안 누르면 저주는 평소처럼 터짐 · 삼킨 저주는 터지지 않고 사라짐 · 보스의 저주는 5배로 셈'}","· 안 누르면 저주는 평소처럼 터짐 · 삼킨 저주는 터지지 않고 사라짐 · 보스의 저주는 5배로 셈<br>· 수확과 둘 중 하나만'}")
    R("· 한 마리에게는 플레임 슬래시보다 약하고, 저주를 쌓아 둔 무리에 강함'}","· 한 마리에게는 플레임 슬래시보다 약하고, 저주를 쌓아 둔 무리에 강함<br>· 원혼의 아가리와 둘 중 하나만'}")
    R("if(S.t==='a'&&na>=5||S.t==='b'&&nb>=4)return false}return true}","if(S.t==='a'&&na>=5||S.t==='b'&&(nb>=4||Object.keys(P.subs).some(o=>o!==id&&SKG[o]&&SKG[o]===SKG[id])))return false}return true}")

    # ===== 2. 조준 =====
    # 수확: 끄는 동안 실제로 맞는 부채꼴 · 2타도 끌어서 방향 (그냥 누르면 예전처럼 되돌아 벰)
    R("else if(id==='maw'){const a=dmAim(P.chg.aim);","else if(id==='scythe'){hvAimDraw(P.chg.aim,P.chg.nx?2:1)}\n else if(id==='maw'){const a=dmAim(P.chg.aim);")
    R("if(id==='scythe'&&HV&&HV.k===0&&HV.wait>G.t&&P.dkT>0){hvNext();updSkillBtns();return}",
      "if(id==='scythe'&&HV&&HV.k===0&&HV.wait>G.t&&P.dkT>0){HV.hold=1;try{b.setPointerCapture(e.pointerId)}catch(_){}P.chg={id,b,t:0,ox:e.clientX,oy:e.clientY,aim:null,nx:1};return}")
    R("b.style.background='';if(state!=='play'||G.over)return;const C=CHG[c.id];","b.style.background='';if(state!=='play'||G.over)return;if(c.nx){if(HV)HV.hold=0;hvNext(c.aim);updSkillBtns();return}const C=CHG[c.id];")
    R("function hvNext(){if(!HV||!(HV.wait>G.t)||!(P.dkT>0))return;hvStart(2)}","function hvNext(aim){if(!HV||!(HV.wait>G.t+(HV.hold?-1.5:0))||!(P.dkT>0))return;hvStart(2,aim)}")
    R("f=k===1?hvFace(aim):{L:HV.L,d:HV.d}","f=k===1||aim!=null?hvFace(aim):{L:HV.L,d:HV.d}")
    R("if(c.k===0){if(G.t>c.wait)HV=null;return}","if(c.k===0){if(G.t>c.wait&&!(P.chg&&P.chg.nx&&G.t<c.wait+1.5))HV=null;return}")
    # 안내선이 실제 범위와 다른 것들
    R("else if(id==='landslide'){const a=lsAng(P.chg.aim),L=V.r[l-1]*P.area*(1+.3*cg),W=V.w[l-1]*P.area*(1+.3*cg);","else if(id==='landslide'){const a=lsAng(P.chg.aim),L=lsRW(V.r)*P.area*(1+.3*cg),W=lsRW(V.w)*P.area*(1+.3*cg);")
    R("else if(id==='roar'){aimRing(P.x,P.y+4,V.r[l-1]*P.area*(1+.4*cg),cg,cs)}","else if(id==='roar'){aimRing(P.x,P.y+4,V.r[l-1]*P.area*(1+.15*cg),cg,cs)}")
    R("else if(id==='lunge'){const a=dmAim(P.chg.aim),L=V.L[l-1]*(1+.6*cg);","else if(id==='lunge'){const a=dmAim(P.chg.aim),L=V.L[l-1]*(P.dkT>0?1.3:1);")
    R("aimRing(qx,qy+11,V.r[l-1]*P.area*(1+.35*cg),cg,cs)}","aimRing(qx,qy+11,Math.min(id==='dfog'?109:1e9,V.r[l-1]*P.area*(1+.15*cg)),cg,cs)}")
    R("else if(id==='frost'){const a=dmAim(P.chg.aim),L=VW*(.4+.5*cg);aimChev(P.x,P.y+8,a,L,cg,col||'#9fe0ff',14)}\n","")

    # ===== 3. 얼음맵 초반: 처음 2분은 서리 갉이 떼 + 병사 1~2 · 뒤에도 병사를 줄임 (체력·피해·경험치는 맵 보정이 몸 하나당으로 맞춰 줌) =====
    R(" [['fsoldier',3]],\n [['fsoldier',2.6],['fassn',.5]],\n [['fsoldier',2.4],","\n [['gnasher',2.2],['fsoldier',.45]],\n [['gnasher',1.3],['fsoldier',.6],['fassn',.5]],\n [['fsoldier',1.4],")
    for a,b in (("[['fsoldier',2.2],['orcar',1.2],['fassn',.8]","[['fsoldier',1.3],['orcar',1.2],['fassn',.8]"),("[['fsoldier',2],['orcar',1.2],['fassn',.9]","[['fsoldier',1.2],['orcar',1.2],['fassn',.9]"),("[['fsoldier',2],['orcar',1.3],['fassn',1]","[['fsoldier',1.2],['orcar',1.3],['fassn',1]"),("[['fsoldier',1.8],['orcar',1.3],['fassn',1.1]","[['fsoldier',1.1],['orcar',1.3],['fassn',1.1]"),("[['fsoldier',1.8],['orcar',1.4],['fassn',1.2]","[['fsoldier',1.1],['orcar',1.4],['fassn',1.2]"),("[['fsoldier',1.6],['orcar',1.4],['fassn',1.3]","[['fsoldier',1],['orcar',1.4],['fassn',1.3]"),("[['fsoldier',1.6],['orcar',1.5],['fassn',1.4]","[['fsoldier',1],['orcar',1.5],['fassn',1.4]"),("[['fsoldier',1.6],['orcar',1.5],['fassn',1.5]","[['fsoldier',1],['orcar',1.5],['fassn',1.5]")):R(a,b)
    R("ice:['gnasher','fsoldier','reindeer']}","ice:['gnasher','fsoldier','gnasher','reindeer','gnasher']}")
    R("const tp=L[made%L.length],n=ri(1,2),","const tp=L[made%L.length],n=tp==='gnasher'?ri(3,4):ri(1,2),")
    R("m.xpm=1.6*(m.xpm||1)","m.xpm=(tp==='gnasher'?.6:1.6)*(m.xpm||1)")

    # ===== 4. 몹 크기 (HAN 07:28 "인간형 잡몹들은 기본적으로 나보다 너무 크면 안돼", 07:29 중장갑은 조금 커도 됨) =====
    # 주인공 44 기준: 보통 인간형 40 이하 (웅크린 암살자 34), 중장갑 53 (1.2배). 그림 · 몸통 · 근접 거리를 함께 줄임
    R("ED.cguard.r=16;ED.rshield.r=17;ED.yetiN.r=12;ED.iblade.r=12;ED.ibrute.r=17;","ED.cguard.r=16;ED.rshield.r=17;ED.yetiN.r=12;ED.iblade.r=12;ED.ibrute.r=17;\n{const ZS={fsoldier:.86,fassn:.77,fmage:.87,mFrost:.91,mDig:.91,mSquire:.87,mXbow:.9,mPriest:.91,cguard:.78,rshield:.72};for(const k in ZS){const d=ED[k],z=ZS[k];d.sc=(d.sc||1)*z;d.h*=z;d.r*=z;d.zs=z}}")
    R("e.hitDone=true;if(d<eR(e)+14){hurtP(e.dmg,false,e);if(P.angel<=0)P.slowT","e.hitDone=true;if(d<eR(e)+14*(D.zs||1)){hurtP(e.dmg,false,e);if(P.angel<=0)P.slowT")
    R("else if(e.cd<=0&&d<eR(e)+12){e.act='atk';e.at=0;e.ad=.85;e.hitAt=.55","else if(e.cd<=0&&d<eR(e)+12*(D.zs||1)){e.act='atk';e.at=0;e.ad=.85;e.hitAt=.55")
    R("if(!e.hitDone&&d<eR(e)+10){e.hitDone=true;hurtP(e.dmg*1.3","if(!e.hitDone&&d<eR(e)+10*(D.zs||1)){e.hitDone=true;hurtP(e.dmg*1.3")
    R("if(d<eR(e)+12&&dx*e.f>-6)","if(d<eR(e)+12*(D.zs||1)&&dx*e.f>-6)")
    R("if(d<eR(e)+28&&dx*e.f>-4&&Math.abs(dy)<16)","if(d<eR(e)+28*(D.zs||1)&&dx*e.f>-4&&Math.abs(dy)<16*(D.zs||1))")
    R("e.cd<=0&&d<eR(e)+22){e.act='atk';e.at=0;e.ad=1.15","e.cd<=0&&d<eR(e)+22*(D.zs||1)){e.act='atk';e.at=0;e.ad=1.15")
    R("const R=eR(e)+13+(D.reach||0);","const R=eR(e)+(13+(D.reach||0))*(D.zs||1);")

    # ===== 6. 타격감 (HAN: 낙뢰 떨어질 때 멈춤만 빼고) =====
    R("if(c.k===1){(SRC='scythe',hitE)(e,c.bd*V.a[c.l]*bfac(e),hx,hy,40);if(!e.dead)crsAdd(e,1);","if(c.k===1){(SRC='scythe',hitE)(e,c.bd*V.a[c.l]*bfac(e),hx,hy,40);if(!e.dead){crsAdd(e,1);hvPush(e,1)}")
    R("(SRC='scythe',hitE)(e,c.bd*V.b[c.l]*(1+V.cx*cx)*bfac(e),hx,hy,60);","(SRC='scythe',hitE)(e,c.bd*V.b[c.l]*(1+V.cx*cx)*bfac(e),hx,hy,60);hvPush(e,2,cx);cs+=cx;")
    R("hx=P.x,hy=P.y-12;let n=0;","hx=P.x,hy=P.y-12;let n=0,cs=0;")
    R("if(n){sfx('boom');if(c.k===2)addShake(2.2,.12)}}","if(n)hvFeel(cs)}")
    # 사신의 돌격: 뚫고 지나갈 때 첫 적에서 손맛 · 아무도 못 맞히면 조용히 내려앉음
    R("set.add(e);(SRC='lunge',hitE)(e,g.dmg*mul*bfac(e),px,py,30);","set.add(e);(SRC='lunge',hitE)(e,g.dmg*mul*bfac(e),px,py,30);if(!g.fc&&g.a!=null&&!g.gh){g.fc=1;hsAdd(.04);kick(g.a,2.5);sfx('k_bone')}")
    R("(SRC='lunge',hitE)(e,g.dmg*.6*bfac(e),P.x,P.y,90);","g.sn=(g.sn||0)+1;(SRC='lunge',hitE)(e,g.dmg*.6*bfac(e),P.x,P.y,90);")
    R("addShake(3,.2);G.hs=Math.max(G.hs||0,.05);sfx('boom')}}","if(g.sn||g.hit.size){addShake(3,.2);G.hs=Math.max(G.hs||0,.05);sfx('boom')}else{addShake(.8,.06);sfx('k_dust')}}}")
    # 낙뢰: 멈춤 없이 흔들림만 크게
    R("addShake(s0.dk?2.2:1.4,.1);snd('skThunder'","addShake(s0.dk?3.6:2.6,.18);snd('skThunder'")
    # 저주받은 창: 꿴 수만큼 세게, 창 하나에 한 번
    R("addShake(3,.15);sfx('k_bone')}","if(!b.pinF){b.pinF=1;const n=(b.drag&&b.drag.length)||1,q=Math.min(1,(n-1)/6);addShake(3+4*q,.15+.12*q);hsAdd(.05+.05*q);kick(a,2+4*q);sfx('k_bone');if(n>=3)sfx('boom')}}")

    # ===== 5. 얼어붙은 창술사: 새 그림 1.35배 · 찌르기·던지기 거리, 창, 경고도 1.35배 =====
    R("fr[6]===23?ASSET.anim26:","fr[6]===24?ASSET.ln37:fr[6]===23?ASSET.anim26:",5)
    R("ED.cguard.r=16;ED.rshield.r=17;","ED.lancer.h=48;ED.lancer.r=13;ED.cguard.r=16;ED.rshield.r=17;")
    R("const want=62;","const want=84;")
    R("if(d<30)L.push(['back',3]);if(d>24&&d<100)L.push(['thr',3]);if(d>45)L.push(['spear',2]);","if(d<40)L.push(['back',3]);if(d>32&&d<135)L.push(['thr',3]);if(d>60)L.push(['spear',2]);")
    R("u>14&&u<R+5&&v<11","u>18&&u<R+7&&v<15")
    R("warnL(e.x,e.y+4,e.ba,96,8,","warnL(e.x,e.y+4,e.ba,130,11,")
    R("lnStab(e,96,","lnStab(e,130,")
    R("Math.cos(a)*58,y:e.y+Math.sin(a)*50","Math.cos(a)*78,y:e.y+Math.sin(a)*68")
    R("e.lift=Math.sin(k*3.14)*14;fr('back'","e.lift=Math.sin(k*3.14)*19;fr('back'")
    R("warnL(e.x,e.y+4,e.ba,185,8,.85","warnL(e.x,e.y+4,e.ba,250,11,.85")
    R("S.l>175","S.l>236")
    R("Math.hypot(P.x-S.x,P.y-S.y)<12","Math.hypot(P.x-S.x,P.y-S.y)<15")
    R("C.sp={x:e.x+Math.cos(e.ba)*14","C.sp={x:e.x+Math.cos(e.ba)*19")
    R("duSpr('spf',Math.floor(S.t*14)%4,S.x,S.y-3,S.a,1)","duSpr('spf',Math.floor(S.t*14)%4,S.x,S.y-4,S.a,1.35)")
    R("duSpr('sps',S.t<.2?0:1,S.x,S.y+9,0,1,","duSpr('sps',S.t<.2?0:1,S.x,S.y+9,0,1.35,")
    R("warnC(e.x,e.y+8,36,.8","warnC(e.x,e.y+8,48,.8")
    R("xfx('spk',e.x,e.y+10,.7,1.15)","xfx('spk',e.x,e.y+10,.7,1.55)")
    R("if(X.d<36)duHurt(1,P.x,P.y,1)","if(X.d<48)duHurt(1,P.x,P.y,1)")

    # ===== 7. 능력치 자동 상승 (HAN 01-01 00:19 "응, 이 수치로") · 스탯 카드·스탯 포인트 없앰 · 헤이스트는 펫이 =====
    R(" const k=id=>SAVE.sk[id]||0,S=id=>P.subs[id]||0;\n const maxhp=Math.round(150*(1+.08*k('hp'))*(1+.1*S('hpp'))*(1+.01*fLv('hp'))),def=k('skin'),atk=1+S('atkp')*.05,spd=1+S('mspd')*.05,",
      " const k=id=>SAVE.sk[id]||0,S=id=>P.subs[id]||0,LQ=lvQs();for(const id in P.subs)if(SK[id]&&SK[id].t==='s'){delete P.subs[id];if(P.free)delete P.free[id]}\n const maxhp=Math.round(150*(1+.08*k('hp'))*(1+LVST.hp*LQ)*(1+.01*fLv('hp'))),def=k('skin'),atk=1+LVST.atk*LQ,spd=1+LVST.spd*LQ,")
    R("P.aspd=(1-.04*k('aspd'))/(1+.08*S('aspd2'));","P.aspd=(1-.04*k('aspd'))/(1+LVST.aspd*LQ);")
    R("P.critD=.1*k('critd')+(S('xatk')?SKV.xatk[S('xatk')-1]:0);","P.critD=.1*k('critd')+LVST.critD*LQ;")
    R("P.area=(1+.06*k('marea'))*(1+.08*S('area'));","P.area=(1+.06*k('marea'))*(1+LVST.area*LQ);")
    R("P.dmgTake=(1-.03*k('skin'))*(1-.06*S('armor'));","P.dmgTake=(1-.03*k('skin'))*(1-LVST.take*LQ);")
    R("P.xpN=xpNeed(P.lv);G.lvQ++;G.lvS=(G.lvS||0)+1;","P.xpN=xpNeed(P.lv);G.lvQ++;recalc();")
    R("function lvP(){return G?Math.max(G.lvQ||0,G.lvS||0):0}","function lvP(){return G?(G.lvQ||0):0}")
    R(" for(const k of T?['k']:['k','s']){if(!T&&pt(k)<=0)"," for(const k of ['k']){if(!T&&pt(k)<=0)")
    R("'스킬과 능력치를 하나씩 고르세요'","'스킬을 하나 고르세요'")
    R(" for(const k of T?['k']:['s','k']){const p=pt(k),ops=LVO[k];"," for(const k of ['k']){const p=pt(k),ops=LVO[k];")
    R("+row('버튼','b',4)+row('스탯','s',6)}","+row('버튼','b',4)}")
    R("<b>스탯</b><div class=\"pgrid\">${gi('s')}</div>","<b>레벨 능력치</b>${lvStatHTML()}")
    R("+grp('stat','📊 스탯',skr('s'))","+grp('stat','📊 레벨 능력치',lvStatHTML())")
    R("function updPika(dt){if(PET)petUpd(dt);","function updPika(dt){if(PET){petUpd(dt);petHaste()}")
    R("const dt=(inB?dtA*(1-BS*.5):dtA)*(e.cslT>G.t?1-e.cslS:1);","const dt=(inB?dtA*(1-BS*.5):dtA)*(e.cslT>G.t?1-e.cslS:1)*(e.hsE>G.t?1.3:1);")

    # ===== 8. 뼈 벽은 마나를 쓰지 않음 (HAN 01-01 00:24) · 영혼 저당으로 마나가 0이거나 모자라도 나감 =====
    R(",cspear:20,bwall:30,",",cspear:20,bwall:0,")
    R("case 'bwall':return `마나 30 · 쿨타임 ${V.cd[i]}초","case 'bwall':return `마나 없음 · 쿨타임 ${V.cd[i]}초")
    R("if(P.mp<mcost('bwall'))return 'mp';return null}","if(mcost('bwall')>0&&P.mp<mcost('bwall'))return 'mp';return null}")
    R("w.classList.toggle('bwno',P.mp<mcost('bwall'))","w.classList.toggle('bwno',mcost('bwall')>0&&P.mp<mcost('bwall'))")
    R("cg=Math.max(0,Math.min(cg,(P.mp-base)/(base*CHG.bwall.k)));P.mp-=base*(1+CHG.bwall.k*cg);","if(base>0){cg=Math.max(0,Math.min(cg,(P.mp-base)/(base*CHG.bwall.k)));P.mp-=base*(1+CHG.bwall.k*cg)}")
    R("if(!useMP(mcost('bwall')))return;useBtn('bwall',0,a);","if(mcost('bwall')>0&&!useMP(mcost('bwall')))return;useBtn('bwall',0,a);")
    R("P.mp-=mcost('bwall');useBtn('bwall',0,null);","P.mp-=mcost('bwall');useBtn('bwall',0,null);")

    # ===== 9. 그림자 기사는 한 판에 한 번 (HAN 01-01 00:30 "응, 둘 다 넣자") · 횟수는 이어하기에도 남음 (G.skN) =====
    R("G.mt>=360&&ANIM.sKnight){","G.mt>=360&&!(G.skN>=1)&&ANIM.sKnight){")
    R("const p=ringPos(),o=spawnE('sKnight',p.x,p.y);if(o)toast(","const p=ringPos(),o=spawnE('sKnight',p.x,p.y);if(o)G.skN=1;if(o)toast(")
    # ===== 10. 아가리·수확 피해 +30% (같은 메시지) · 저주 배율은 그대로 =====
    R("maw:{cd:[14,13,12,11,10],m:[2.4,2.9,3.5,4.2,5],r:[36,39,42,45,48]},scythe:{cd:[13,12,11,10,9],a:[1.48,1.75,2.12,2.54,3],b:[1.97,2.34,2.83,3.38,4],cx:.5},",
      "maw:{cd:[14,13,12,11,10],m:[3.12,3.77,4.55,5.46,6.5],r:[36,39,42,45,48]},scythe:{cd:[13,12,11,10,9],a:[1.92,2.28,2.76,3.3,3.9],b:[2.56,3.04,3.68,4.39,5.2],cx:.5},")
    R("const MWM=(i,c)=>(2+6*Math.min(1,c/10))*[.6,.7,.8,.9,1][i];","const MWM=(i,c)=>(2+6*Math.min(1,c/10))*[.6,.7,.8,.9,1][i]*1.3;")

    # ===== 버전 =====
    R("const VER='v12.36.3';","const VER='v12.37';")
    R('const PATCH=[\n {v:"v12.36.3",','const PATCH=[\n {v:"v12.37",items:['
      '"📈 능력치는 레벨이 오를 때마다 저절로 오름 (30레벨까지): 공격력 +1% · 공격 속도 +1.5% · 치명타 피해 +1.5% · 스킬 범위 +1% · 최대 체력 +1% · 받는 피해 -0.5% · 이동 속도 +0.5% · 레벨업 창에는 스킬 카드만", '
      '"🥚 토게피가 꼬리를 흔들 때 별이 돌고, 결과가 머리 위 큰 글씨와 그림으로 보임", "💨 헤이스트는 펫이 걸어 줌: 적이 몰리거나 정예·보스가 가까우면 6초 동안 공격 속도 +40%, 이동 속도 +25% (25초에 한 번) · 토게피는 가끔 적에게 잘못 건다", '
      '"⛓️ 지배: 혹한의 질주는 자동 스킬이 됨 (쿨타임이 돌아온 다음 대시가 지나간 길을 얼림) · 뼈가시 갑옷이 지배로 옴 (찔린 적은 저주 대신 느려짐)", '
      '"💀 저주: 원혼의 아가리와 수확은 둘 중 하나만 · 둘 다 피해 +30% · 저주 폭발 피해 +15%", '
      '"🌙 수확: 끄는 동안 맞는 범위가 보임 · 2타도 끌어서 방향을 정할 수 있음 (그냥 누르면 되돌아 벰) · 산사태 안내선이 실제 크기와 같게 · 포효·돌격·안개·룬 함정 안내선도 실제에 맞춤", '
      '"🦴 뼈 벽은 마나를 쓰지 않음 (영혼 저당으로 마나가 없어도 나감)", '
      '"💥 타격감: 수확은 닿는 순간 살짝 멈추고 적이 낫 방향으로 쓸려 감 (2타는 저주가 많을수록 묵직) · 낙뢰 흔들림 크게 · 사신의 돌격은 첫 적을 벨 때 손맛, 빗나가면 조용히 · 저주받은 창은 많이 꿸수록 세게 박힘", '
      '"❄️ 얼음 성채 초반 2분은 서리 갉이 떼 위주 · 얼어붙은 병사는 줄이고 작게", '
      '"📏 사람 모양 잡몹은 주인공보다 크지 않게 (웅크린 암살자는 더 작게) · 두꺼운 갑옷을 입은 근위병·방패병은 조금 더 크게", '
      '"🗡️ 얼어붙은 창술사: 새 그림으로 1.35배 · 찌르기·던지기 거리와 경고도 같이 커짐", '
      '"🌑 그림자 기사는 한 판에 한 번만"]},\n {v:"v12.36.3",')
    # 헤이스트 그림: 예전 카드(4초) 기준으로 크기를 잡아서 6초짜리는 처음에 4배로 커졌음 → 시작 시각 기준
    R("const st=G.t-(P.hsT-4),","const st=G.t-(P.hsS!=null?P.hsS:P.hsT-4),")
    # 얼음맵 처음 2분의 서리 갉이: 몸 하나당 보정으로 병사만큼 세게 무는 데다 빨라서, 시험에서 받은 피해가 2배 → 무는 힘만 낮춤
    R("hm*=1+.45*lateQ();e.hp*=hm;e.max=e.hp}}","hm*=1+.45*lateQ();e.hp*=hm;e.max=e.hp;if(e.type==='gnasher'&&G.map==='ice'&&(G.mt||0)<120)e.dmg*=GNK}}")
    # 수확: 스킬 범위 보너스로 맞는 범위만 커지면 보이는 낫 끝보다 멀리 맞음 → 낫·잔상·맞는 범위·안내선을 같이 키우되 폰 화면 안에 머물게 1.08배까지
    R("R=HVS.R*Math.min(1.3,P.area||1)","R=HVS.R*hvK()")
    R("hvBlit((c.k===2?'e':'n')+i,c.a,HVS.blade,al,c.k===2,false)","hvBlit((c.k===2?'e':'n')+i,c.a,HVS.blade*hvK(),al,c.k===2,false)")
    R("lc.arc(0,0,HVS.R*1.25,R(a0),R(a1+.4),false);lc.closePath();lc.clip();hvBlit('t'+tk,tr-90,HVS.trail,al*f,false,mir)","lc.arc(0,0,HVS.R*1.25*hvK(),R(a0),R(a1+.4),false);lc.closePath();lc.clip();hvBlit('t'+tk,tr-90,HVS.trail*hvK(),al*f,false,mir)")

    # ===== 마무리 (HAN 01-01 09:52 "일단 추천대로 다 적용하고 올려줘") =====
    # 저주 폭발 +15% (수확은 그대로)
    R("const cbK=()=>(P.main==='x'?1:.5)*.8;","const cbK=()=>(P.main==='x'?1:.5)*.8*1.15;")
    # 토게피·펫 효과
    R("drawBW(cx,cy);hvDrawU();","drawBW(cx,cy);hvDrawU();pfDrawU();")
    R("drawLunge();hvDraw();hvFxAll()}","drawLunge();hvDraw();hvFxAll();pfDrawO()}")
    R("if(P.hsT>G.t&&KLF.fxH){","if(P.hsT>G.t&&KLF.fxH&&P.hsS==null){")
    R("p.mt={t:0};tgSay('토게… 토게…',0);sfx('k_spark')}","p.mt={t:0};tgSay('토게… 토게…',0);snd('metal_clink',.22)}")
    R("const id=o[0],L=tgOnScreen(),sb=skBase();","const id=o[0],L=tgOnScreen(),sb=skBase();pfRes(kind,o,L);")
    R("function updPika(dt){if(PET){petUpd(dt);petHaste()}","function updPika(dt){pfUpd(dt);if(PET){petUpd(dt);petHaste()}")
