# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.46 판은 'v12.46: v12.44~46 ...'. c44·c45·c46 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.47 (HAN 01-02 14:47~15:05): 마무리 그림·적 NaN / 파괴의 길 돌격 게이지 / 몹 줄이기 / 새 세트 셋
    J=open(D+'/c47/v47.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    # A
    R("function dkMap(n){","function dkMap(n){if(/^fin\\d/.test(n))return n;")
    R("gv44Apply();fn46Frames();ANIM.goatp=GTF;for(const p in DKW)for(const n in DKW[p]){DKW[p][n][6]='dkw'+p;DKW[p][n][7]=/^ln/.test(n)?1:0}","gv44Apply();ANIM.goatp=GTF;for(const p in DKW)for(const n in DKW[p]){DKW[p][n][6]='dkw'+p;DKW[p][n][7]=/^ln/.test(n)?1:0}fn46Frames();")
    R("GV44.fin.forEach((f,i)=>{DKW[p]['fin'+i]=f})","GV44.fin.forEach((f,i)=>{const q=f.slice(0,7);q[6]='gv44';q[7]=0;DKW[p]['fin'+i]=q})")
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){","function hitE(e,dmg,sx,sy,kb,melee,crit){if(!(typeof dmg==='number'&&isFinite(dmg))){nan47(SRC,e);return false}dmg=g47Hit(e,dmg);")
    R("const h=o.max*.35;o.hp=Math.min(o.max,o.hp+h);","if(!(o.max>0&&o.hp>=0))continue;const h=o.max*.35;o.hp=Math.min(o.max,o.hp+h);")
    # B
    R("dk=P.dkT>0;P[CHG.lunge.cd]=V.cd[l]*P.bcdm;","dk=P.dkT>0;P[CHG.lunge.cd]=V.cd[l]*P.bcdm*(pz47()?.5:1);")
    R("dmg:skBase()*V.m[l]*1.2,kd:V.kd[l]","dmg:skBase()*V.m[l]*1.2*(pz47()?.75:1),kd:V.kd[l]")
    R("const mcost=id=>Math.round(MPC[id]*(P.mcm||1));","const mcost=id=>pz47()&&(id==='lunge'||GC47[id])?0:Math.round(MPC[id]*(P.mcm||1));")
    R("function fg46Add(){if(!(P.dkT>0))return;P.fg46=Math.min(5,(P.fg46||0)+1)}","")
    R("function lgStart(l,dk){","function lgStart(l,dk){if(!dk&&pz47())fg46Add();")
    R("const on=P.dkT>0;d.style.display","const on=P.dkT>0||pz47();d.style.display")
    R("if(id==='lunge'&&fn46Can()){fn46Start();updSkillBtns();return}","if(id==='lunge'&&fn46Can()){fn46Start();updSkillBtns();return}if(!gz47Ok(id)){gz47Msg();return}")
    R("function useBtn(id,cg=0,aim=null){","function useBtn(id,cg=0,aim=null){if(!gz47Use(id))return;")
    R("if(id==='lunge')fg46Ui(b);","if(id==='lunge')fg46Ui(b);gz47Ui(b,id);")
    R("b.classList.toggle('nomp',P.mp<mcost('landslide'))","b.classList.toggle('nomp',P.mp<mcost('landslide'));gz47Ui(b,'landslide')")
    # 돌격 무적: 돌진하는 동안만
    R("function lgStart(l,dk){if(!dk&&pz47())fg46Add();const g=P.lng;P.inv=Math.max(P.inv||0,(g?g.d:.2)+.05);","function lgStart(l,dk){if(!dk&&pz47())fg46Add();const g=P.lng;P.inv=Math.max(P.inv||0,g?g.d:.2);")
    R("P.inv=Math.max(P.inv||0,.25);addShake(1.4,.1);sfx('slash')}}","P.inv=Math.max(P.inv||0,.18);addShake(1.4,.1);sfx('slash')}}")
    R("P.inv=Math.max(P.inv||0,.3);const RS=42*P.area","P.inv=Math.max(P.inv||0,.15);const RS=42*P.area")
    R("P.inv=Math.max(P.inv||0,.25);addShake(1.5,.1);sfx('slash');return}if(k==='back'){","P.inv=Math.max(P.inv||0,.2);addShake(1.5,.1);sfx('slash');return}if(k==='back'){")
    R("P.jmpA=a;P.jmpD=c.dmg;P.jmpW=G.t+1;jumpSlam();return}","P.jmpL=1;P.jmpA=a;P.jmpD=c.dmg;P.jmpW=G.t+1;jumpSlam();return}")
    R("g.t+=dt;P.inv=Math.max(P.inv,.1);const k=","g.t+=dt;if(!P.jmpL||g.t<.3)P.inv=Math.max(P.inv,P.jmpL?.05:.1);const k=")
    R("if(g.t>=.55){P.jmp=null;P.critNext=true}}","if(g.t>=.55){P.jmp=null;P.jmpL=0;P.critNext=true}}")
    # C·D
    R("if(s45On()){s45Spawn();return}","if(s45On()){p47Spawn();return}")
    R("p39Spawn();h39();nemUpd();if(s45On())","if(!s45On())p39Spawn();h39();nemUpd();if(s45On())")
    R("gh44(dt);s45Tick(dt);","gh44(dt);s45Tick(dt);s47Tick(dt);")
    R("+(e.k45&&Math.random()<e.k45-1?1:0)","+(e.k45?2:0)")
    R("function gh44Mark(w){if(!w||w.type!=='ghoul'||w.pn44)return;w.pn44=1;","function gh44Mark(w){if(!w||w.type!=='ghoul'||w.pn44)return;w.pn44=1;w.dmg*=.7;")
    R("e.l44={st:'cr',t:0,a,D};n++;e.f=dx<0?-1:1;e.tgH=Math.max(e.tgH||0,.55);","e.l44={st:'cr',t:0,a,D};n++;e.f=dx<0?-1:1;e.tgH=Math.max(e.tgH||0,.75);")
    R("life:.5,col:'#ff3030',own:e,o39:1};WARN.push(e.l44.w);e.w45={t:G.t,L:.5}","life:.7,col:'#ff3030',own:e,o39:1};WARN.push(e.l44.w);e.w45={t:G.t,L:.7}")
    R("if(L.t>=.5){L.st='air'","if(L.t>=.7){L.st='air'")
    R("const VER='v12.46';","const VER='v12.47';")
    R('PATCH=[\n {v:"v12.46",','PATCH=[\n {v:"v12.47",items:["🔥 파괴의 길(주력이 파괴일 때): 사신의 돌격 쿨타임 절반·마나 없음·한 타 피해 -25% · 돌격으로 게이지를 모아 플레임 슬래시(2)·산사태(3)·마무리(5)를 씀 (마나 안 씀) · 돌격을 안 배웠으면 Lv1을 줌", "👥 몹 줄임: 평소 한 세트(정예 1 + 부하 3), 후반에 가끔 두 세트 · 화면 8마리까지 · 부하 체력 +40% · 한 마리당 경험치·진행·게이지·콤보·골드 올림 · 부하의 예고 공격이 더 자주 (동시에 2마리까지)", "🛡️ 새 세트: 보호(방패 정예는 정면을 막음, 등 뒤나 정면 승부로 깨짐) · 기습(부하 둘이 사라졌다가 등 뒤에 나타남) · 의식(뒤의 주술사가 6초 주문, 못 끊으면 쓰러진 부하가 일어나고 정예가 세짐)", "⚔️ 돌격 무적은 돌진하는 동안만 · 구울: 평타 약하게, 덮치기 예고 0.7초로 더 아프게 · 마무리 일격 때 해골로 돌아가던 그림 고침"]},\n {v:"v12.46",')
