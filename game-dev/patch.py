# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.47 판은 'v12.47: ...'. c47/v47.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.47.1 (HAN 01-02 15:29~15:45 "다 올려!!"): 마무리 빈 화면 · 돌격 · 적 · 세트 · 마나 바 · 큰 적 순서
    J=open(D+'/c471/v471.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    # 1. 빈 화면: 잔상·빛이 마무리 그림(gv44)을 물들일 때 ASSET.k[NaN] 오류 → 그 칸 추가(다른 그림 이름도 ASSET에 있으면 그대로)
    R("key.slice(0,3)==='dkw'?ASSET[key]:ASSET.k[+key[1]].img","key.slice(0,3)==='dkw'||!/^k\\d$/.test(key)&&ASSET[key]?ASSET[key]:ASSET.k[+key[1]].img")
    # 2. 마무리 편하게: 흰 번쩍임 없음, 무적 깜빡임 없음, 작고 부드러운 확대
    R("addShake(6,.3);G.flash=Math.max(G.flash||0,.12);snd('blood_splat',.6)","addShake(4,.25);snd('blood_splat',.6)")
    R("F.zm=1;P.zIn=Math.max(P.zIn||0,.35);G.hs=","F.zm=1;G.hs=")
    R("if(P.zIn>0){P.zIn-=dt;f=Math.max(f,.95)*1.12}","if(P.fn46&&P.fn46.zm)f=Math.max(f,.95)*1.06;else if(P.zIn>0){P.zIn-=dt;f=Math.max(f,.95)*1.12}")
    R("P.lsIn>0?16:P.zIn>0?14:","P.lsIn>0?16:P.fn46&&P.fn46.zm?5:P.zIn>0?14:")
    R("const flick=P.inv>0&&P.angel<=0&&!P.revT&&Math.floor(P.inv*20)%2;","const flick=P.inv>0&&P.angel<=0&&!P.revT&&!P.fn46&&Math.floor(P.inv*20)%2;")
    # 3. 사신의 돌격: 2/3/4타, 한 타 2배, 누를 때마다 스틱 방향, 돌진 무적 없음, 게이지는 잘 칠 때
    R("return b.concat(b)}","return b}")
    R("function lgStart(l,dk){if(!dk&&pz47())fg46Add();const g=P.lng;P.inv=Math.max(P.inv||0,g?g.d:.2);if(!dk){P.lgc=null;if(g)g.spin=0;return}if(g)g.dmg*=.65;fg46Add();","function lgStart(l,dk){P.lgU={p:0};const g=P.lng;if(!dk){P.lgc=null;if(g)g.spin=0;return}if(g)g.dmg*=1.3;fg46Add();")
    R("function fg46Add(){const pz=pz47();if(!(P.dkT>0)&&!pz)return;P.fg46=Math.min(5,(P.fg46||0)+(pz&&P.dkT>0?.5:1))}","function fg46Add(){if(pz47()||!(P.dkT>0))return;P.fg46=Math.min(5,(P.fg46||0)+1)}")
    R("P.spS=G.t;SPR.push({t:0});P.inv=Math.max(P.inv||0,.15);","P.spS=G.t;SPR.push({t:0});")
    R("P.inv=Math.max(P.inv||0,.2);addShake(1.5,.1);sfx('slash');return}if(k==='back'){","addShake(1.5,.1);sfx('slash');return}if(k==='back'){")
    R("P.inv=Math.max(P.inv||0,.18);addShake(1.4,.1);sfx('slash')}}","addShake(1.4,.1);sfx('slash')}}")
    R("if(!P.jmpL||g.t<.3)P.inv=Math.max(P.inv,P.jmpL?.05:.1);","if(!P.jmpL)P.inv=Math.max(P.inv,.1);")
    R("if(aim!=null)a=aim;else{const tg=lungeTarget(D*1.15);","if(aim==null&&dk&&JOY.active&&Math.hypot(JOY.dx,JOY.dy)>.25)aim=Math.atan2(JOY.dy,JOY.dx);if(aim!=null)a=aim;else{const tg=lungeTarget(D*1.15);")
    R("let b40=0;if(e&&!e.dead&&e.d&&wc45(e))dmg*=1.25;","let b40=0;const w471=!!(e&&!e.dead&&e.d&&wc45(e));if(w471)dmg*=1.25;")
    R("const r35x=hitE1(e,dmg,sx,sy,kb,melee,crit,h39,s39);","const r35x=hitE1(e,dmg,sx,sy,kb,melee,crit,h39,s39);if(s39==='lunge'&&r35x!==false)lg471(e,w471,b40);")
    R("(Lv1 4타 · Lv3 6타 · Lv5 8타, 한 타는 35% 약함)","(Lv1 2타 · Lv3 3타 · Lv5 4타, 한 타는 30% 강함)")
    R("· 돌진 중 무적 ·","· 기술을 준비하는 적을 맞히면 끊고 0.3초 무적 (돌진 자체는 무적 아님) ·")
    # 4. 적: 체력 +25% · 평타 +30% · 경고 공격 +40% · 준비 15% 빠르게 · 한 방 상한 60%
    R("e.dk45=dk45(e);e.dmg=e.dk45*(d.boss?10:d.elite?5:4)}","e.dk45=dk45(e);e.dmg=e.dk45*(d.boss?10:d.elite?5*1.3:4*1.3);if(!d.boss){e.hp*=1.25;e.max*=1.25}}")
    R("else if(rec)p=w.L<.7?12:w.L<=1?18:23;","else if(rec)p=(w.L<.7?12:w.L<=1?18:23)*1.4;")
    R("*(e.hsE>G.t?1.3:1);","*(e.hsE>G.t?1.3:1)*wu47(e);")
    R("for(const w of WARN)if(!w.hold)w.t+=dt;","for(const w of WARN)if(!w.hold)w.t+=dt*(w.own?wu47(w.own):1);")
    R("d>P.maxhp*.4&&!G.test){d=Math.round(P.maxhp*.4);","d>P.maxhp*.6&&!G.test){d=Math.round(P.maxhp*.6);",2)
    R("cap:d>=Math.round(P.maxhp*.4)","cap:d>=Math.round(P.maxhp*.6)")
    # 5. 세트: 40%부터 50% 확률로 둘 · 쉬는 시간 5초 · 보상 2.1배
    R("if(G.t<G.s47e+3)return","if(G.t<G.s47e+5)return")
    R("csPct(G.mt||0)>=60&&G.s47two","csPct(G.mt||0)>=40&&G.s47two")
    R("G.s47two=Math.random()<.35","G.s47two=Math.random()<.5")
    R("s47Rw(el,3.2);","s47Rw(el,2.1);")
    R("s47Rw(w,3.2);","s47Rw(w,2.1);")
    # 6. 파괴의 길 마나 바
    R("pz47Tick();if(!S45.length)return;","pz47Tick();mp47Ui();if(!S45.length)return;")
    # 7. 큰 적 그리는 순서
    R("if(o.d&&o.type&&o.h)return o.y+o.h*.42-2;","if(o.d&&o.type&&o.h)return o.y+o.h*.42-2-(big47(o)?Math.min(14,(o.r||8)*.6):0);")
    R("}finally{if(_al)lc.restore()}}drawOil(0);","}finally{if(_al)lc.restore()}}gh47Draw(list);drawOil(0);")
    R("const VER='v12.47';","const VER='v12.47.1';")
    R('PATCH=[\n {v:"v12.47",','PATCH=[\n {v:"v12.47.1",items:["🖤 마무리 일격 때 화면이 텅 비던 버그 고침 (대시·돌격 잔상이 남아 있을 때) · 흰 번쩍임과 깜빡임을 없애고 확대는 작고 부드럽게", "💀 사신의 돌격(데스나이트) 2/3/4타로 줄이고 한 타는 두 배 · 누를 때마다 스틱 방향 · 돌진 중 무적 없음 · 기술을 준비하는 적을 맞히면 끊고 0.3초 무적", "🔥 파괴의 길 게이지: 그냥 맞히면 한 번 쓸 때 1칸 · 기술을 준비하는 적을 끊거나 등을 치면 맞힐 때마다 1칸 · 마나 바 대신 돌격 게이지", "👹 적: 체력 +25% · 평타 +30% · 경고 공격 +40% · 준비 동작 15% 빠르게 · 한 방 상한 60% · 세트는 진행 40%부터 절반 확률로 둘, 세트 사이 5초 쉼, 세트 보상 줄임 · 큰 적 뒤에 서면 주인공이 흐리게 비쳐 보임"]},\n {v:"v12.47",')
