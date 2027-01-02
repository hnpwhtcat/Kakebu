# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.43 판은 'v12.43: 전멸 장판'. c43/v43.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.44~46 (HAN 01-02 14:07 "응 12.46까지 한번에 올리자"): 묘지 새 단장·버그 / 피해 표·세트 / 돌격 게이지·마무리 일격
    import os
    J=open(D+'/c44/v44.js').read().replace('__GV44__',open(D+'/art44/gv44.json').read())+'\n'+open(D+'/c45/v45.js').read()+'\n'+open(D+'/c46/v46.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    # A. 그림
    R("fr[6]===25?ASSET.bg40:","fr[6]===26?ASSET.gv44:fr[6]===25?ASSET.bg40:",5)
    R("a35();ANIM.tyrant=TYF;","a35();ANIM.tyrant=TYF;gv44Apply();fn46Frames();")
    R("function animFrame(id,e,mv){const A=ANIM[id];if(e.dfr)","function animFrame(id,e,mv){const A=ANIM[id];if(e.act==='atk'&&e.bwK==='b'&&A.atkB&&!e.dfr){const L=A.atkB;return L[Math.min(L.length-1,Math.floor(e.at/e.ad*L.length))]}if(e.dfr)")
    R("t:0,boss:d.boss,sc:d.sc});","t:0,boss:d.boss,sc:d.sc,dd:e.type==='gkeeper'?2.5:0,fo:e.type==='gkeeper'?7:0});")
    R("Math.floor(c.t/((c.boss?1.2:.6)/L.length))","Math.floor(c.t/((c.dd||(c.boss?1.2:.6))/L.length))")
    R("const fo=c.boss?3.2:1.4","const fo=c.fo||(c.boss?3.2:1.4)")
    R("c.t<=(c.boss?(c.bs==='gk'||c.bs==='bk'?1e9:4):2)","c.t<=(c.fo?c.fo+.9:c.boss?(c.bs==='gk'||c.bs==='bk'?1e9:4):2)")
    R("if(xw)wk41(w);else tr39(w)","if(xw)wk41(w);else{tr39(w);gh44Mark(w)}",2)
    # A. 버그
    R("if(!G.paused){const sp=SAVE.gspd","if(!G.paused&&dt>0){const sp=SAVE.gspd")
    R("const pay=Math.min(P.debt,P.debt/Math.max(dt,P.mgPay||dt)*dt);","const pay=Math.min(P.debt,(P.mgPay||0)>dt?P.debt*dt/P.mgPay:P.debt);")
    R("function hurtP(dmg,fromFly,src){","function hurtP(dmg,fromFly,src){if(!(typeof dmg==='number'&&isFinite(dmg)))return;dmg=dm45Hit(dmg,fromFly,src);")
    R('"rh0":[619,1043,456,313,228.0,313]','"rh0":[619,1043,221,313,110.5,313]')
    R('"rh1":[1136,0,693,345,346.5,345]','"rh1":[853,1043,221,313,110.5,313]')
    R("updPB(dt);updEB(dt);updHZ(dt);updPK(dt);updFX(dt);\n}","updPB(dt);updEB(dt);updHZ(dt);updPK(dt);updFX(dt);nan44();fn46Tick(dt);\n}")
    R("updEnemies(dt);op39Upd();ex40(dt);","updEnemies(dt);gh44(dt);s45Tick(dt);op39Upd();ex40(dt);")
    # A. 저주·게이지·대기 중인 적
    R("Math.random()<.02*P.fam.x){e.cxP","Math.random()<.02*P.fam.x*(P.main==='x'?1:.7)){e.cxP")
    R("if(d.duel||d.hero)dkDuG(e,","if(d.duel||d.hero||e.csCh)dkDuG(e,")
    R("const F=e.d.hero?HPV:DU;","const F=e.d.hero?HPV:e.csCh?e:DU;")
    R("if(P.revT<=0)skills(dt);","if(P.revT<=0)rk44(()=>skills(dt));")
    R("updDemonSk(dt);updBW(dt);updDK(dt);updCMP(dt);","rk44(()=>{updDemonSk(dt);updBW(dt)});updDK(dt);rk44(()=>updCMP(dt));")
    # B. 피해 표·세트·반격
    R("if(so&&so.b42T>G.t&&so.b42M)dmg*=so.b42M;","if(!Q45&&so&&so.b42T>G.t&&so.b42M)dmg*=so.b42M;")
    R("e.pr42=k42}}","e.pr42=k42}}dm45Init(e);")
    R("let b40=0;if(e&&!e.dead&&e.d","let b40=0;if(e&&!e.dead&&e.d&&wc45(e))dmg*=1.25;if(e&&!e.dead&&e.d")
    R("def=k('skin')","def=0")
    R("d:'받는 피해 -1 · 받는 피해 -3%'","d:'받는 피해 -3%'")
    R("p39Spawn();h39();nemUpd();if(nCnt()>=nCap())return;","p39Spawn();h39();nemUpd();if(s45On()){s45Spawn();return}if(nCnt()>=nCap())return;")
    R("function pk41(){if(!G||G.over||G.wp43||G.test||","function pk41(){if(!G||G.over||G.wp43||s45On()||G.test||")
    R("if(G.pkT<=0&&Object.keys(PKS).length<want){G.pkT=1;packSpawn()}","if(G.pkT<=0&&Object.keys(PKS).length<want&&!s45On()){G.pkT=1;packSpawn()}")
    R("progV(e)*gainK()","progV(e)*gainK()*(e.k45||1)")
    R("awkGain(d.boss?40:e.cLead?15:d.elite?8:(e.tr39||e.p39)?2:1)","awkGain((d.boss?40:e.cLead?15:d.elite?8:(e.tr39||e.p39)?2:1)*(e.k45||1))")
    R("cb41Set((P.comboN||0)+(e.execd?2:1));","cb41Set((P.comboN||0)+(e.execd?2:1)+(e.k45&&Math.random()<e.k45-1?1:0));")
    # C. 돌격·마무리
    R("function lgSeq(l){return l<2?['pierce','slam']:l<4?['pierce','back','slam']:['pierce','back','spin','slam']}","")
    R("const seq=lgSeq(l);if(g)g.spin=!seq.includes('spin');","if(g)g.dmg*=.65;fg46Add();const seq=lgSeq(l);if(g)g.spin=!seq.includes('spin');")
    R("const k=c.seq[c.i++],a=lgAim();","const k=c.seq[c.i++],a=lgAim();fg46Add();")
    R("if(k==='slam'){P.lgc=null;P.jmpA=a;","if(k==='slam'){if(c.i>=c.seq.length)P.lgc=null;else c.until=G.t+2.2;P.jmpA=a;")
    R("if(k==='back'){","if(k==='pierce'){const V=SKV.lunge,l=P.subs.lunge-1,D=V.L[l]*1.3,q={x:P.x+Math.cos(a)*D,y:P.y+Math.sin(a)*D*.8};for(let i=0;i<4;i++)obstPush(q,6);P.lng={t:0,d:.2,x0:P.x,y0:P.y,x1:q.x,y1:q.y,a,hit:new Set(),dmg:c.dmg,kd:V.kd[l],cg:0,lv5:false,tt:0,dk:true,spin:0};P.inv=Math.max(P.inv||0,.25);addShake(1.5,.1);sfx('slash');return}if(k==='back'){")
    R("id=bslot(si);if(!id)return;if(P.dkFlt)return;","id=bslot(si);if(!id)return;if(P.dkFlt)return;if(id==='lunge'&&fn46Can()){fn46Start();updSkillBtns();return}")
    R("b.classList.toggle('nomp',P.mp<mcost(id));if(id==='lunge'||","b.classList.toggle('nomp',P.mp<mcost(id));if(id==='lunge')fg46Ui(b);if(id==='lunge'||")
    R("function knightName(){","function knightName(){if(P.fn46&&P.fn46.i!=null&&P.dkT>0)return 'fin'+P.fn46.i;")
    R("drawThunderTop(cx,cy);bg40Draw(cx,cy);wp43Top(cx,cy);","drawThunderTop(cx,cy);bg40Draw(cx,cy);wp43Top(cx,cy);fn46Draw(cx,cy);")
    R("(Lv1 2타 · Lv3 3타 · Lv5 4타)","(Lv1 4타 · Lv3 6타 · Lv5 8타, 한 타는 35% 약함)<br>· 데스나이트: 돌격 한 타마다 돌격 게이지 1칸 (버튼 위 점 5개) · 가득 차면 돌격이 쿨타임일 때 버튼이 <b>마무리</b>로 바뀜: 가까운 가장 강한 적 하나의 등 뒤로 순간이동해 꿰뚫고 뽑아냄 (처치하면 게이지 절반)")
    R("const VER='v12.43';","const VER='v12.46';")
    R('PATCH=[\n {v:"v12.43",','PATCH=[\n {v:"v12.46",items:["🪦 묘지 새 단장: 망자의 왕(조금 더 큼)·묘지기·살덩이 골렘·구울 새 그림 · 구울은 웅크렸다가 덮침(대시로 맞받아치면 정면 승부) · 묘지기는 무덤에 묻히며 쓰러짐", "⚔️ 적 피해를 표로 정리: 자잘한 공격은 약하게, 예고가 긴 공격일수록 아프게 · 적은 정예 1 + 부하 3~4 세트로 와서 역할을 나눔 (돌진 세트 · 원거리 세트) · 예고 중인 적을 때리면 피해 +25% · 부하는 체력이 낮으면 한 번 물러났다가 다른 쪽에서 돌아옴", "💀 사신의 돌격(데스나이트) 4/6/8타 · 돌격 게이지가 차면 마무리 일격", "🛠️ 체력이 NaN이 되던 문제 · 공성추 그림이 둘로 보이던 문제 · 강철 피부는 -3%만 · 저주가 주력이 아니면 저주 확률 -30% · 왕성 적장도 일기토처럼 게이지 · 줄지어 기다리는 적은 자동 스킬이 노리지 않음"]},\n {v:"v12.43",')
