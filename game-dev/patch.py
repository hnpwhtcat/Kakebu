# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.47.1 판은 'v12.47.1: ...'. c471/v471.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.47.2 (HAN 01-02 16:19~16:36 "응"): 보스 덮기 · 잡몹 떼 · 돌격 +1 · 설정 세 묶음 · 공격 예고 시간
    J=open(D+'/c472/v472.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    R("function wu47(e){return e&&e.d&&!e.d.boss&&!e.d.duel&&!e.d.hero&&e.w45&&!(e.stunT>0)&&!(e.frozen>0)&&G.t-e.w45.t<e.w45.L*.85?1/.85:1}","")
    # 1. 보스
    R("try{lc.save();drawMon(e,0)}catch(_){}finally{lc.restore()}}}","try{lc.save();drawMon(e,0)}catch(_){}finally{lc.restore()}bt47(e)}}")
    # 2. 잡몹 떼: 70초마다 15 → 2분마다 6
    R("if(!(G.h39T>0))G.h39T=G.t+70;if(G.t<G.h39T)return;G.h39T=G.t+rand(65,75);","if(!(G.h39T>0))G.h39T=G.t+120;if(G.t<G.h39T)return;G.h39T=G.t+rand(115,125);")
    R("for(let i=0;i<15;i++){const e=spawnE(wpickE(L)","for(let i=0;i<6;i++){const e=spawnE(wpickE(L)")
    # 3. 파괴의 길: 이미 배웠으면 +1 (한 판에 한 번, 레벨 한도까지)
    R("function pz47Tick(){if(!pz47()||P.subs.lunge||!G||G.test)return;P.subs.lunge=1;","function pz47Tick(){if(!pz47()||!G||G.test||G.pz47g)return;G.pz47g=1;if(P.subs.lunge){if(P.subs.lunge<skCap('lunge')){P.subs.lunge++;try{recalc()}catch(_){}try{updSkillBtns()}catch(_){}TX.push({x:P.x,y:P.y-40,v:'파괴의 길: 사신의 돌격 +1',t:0,col:'#ffb070'})}return}P.subs.lunge=1;")
    # 4·5. 설정: 예전 적 설정은 고정, 새 설정(종류별 공격·체력, 세트, 예고 시간)
    R("function SR(k){","function SR(k){if(FX47[k]!=null)return FX47[k];")
    R("dm45Init(e);\n","st47(e);dm45Init(e);\n")
    R("e.dk45=dk45(e);e.dmg=","e.dk45=dk45(e)*st47D(e);e.dmg=")
    R("function prom47(e){if(!e||e.d.elite||e.elite)return;e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=1.6;if(e.dk45)e.dk45*=SVe('eldmg')/100;","function prom47(e){if(!e||e.d.elite||e.elite)return;e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=1.6;if(e.dk45)e.dk45*=SVe('eldmg')/100;st47P(e);")
    R("if(S45.length>=(two?2:1))return;","if(S45.length>=st47N(two))return;")
    R("if(scr47()+4>8)return;","if(scr47()+S47('folN')+1>st47Cap())return;")
    R("if(G.t<G.s47e+5)return","if(G.t<G.s47e+S47('rst'))return")
    R("const S={el,fol:[],t:G.t,kind},roles=","const FN=S47('folN'),CI=Math.min(2,FN-1),S={el,fol:[],t:G.t,kind},roles=")
    R("for(let i=0;i<3;i++){let tp=wpickE(TR.length?TR:L);if(kind==='rit'&&i===2){","for(let i=0;i<FN;i++){let tp=wpickE(TR.length?TR:L);if(kind==='rit'&&i===CI){")
    R("w.r45=s45Rng(w.d)?'ranged':roles[i];w.sg45=i%2?1:-1;w.set45=S;s47Rw(w,2.1);if(kind==='amb'&&i<2)w.a47={cd:rand(3,5)};if(kind==='rit'&&i===2){","w.r45=s45Rng(w.d)?'ranged':roles[i]||'side';w.sg45=i%2?1:-1;w.set45=S;s47Rw(w,2.1);if(kind==='amb'&&i<2)w.a47={cd:rand(3,5)};if(kind==='rit'&&i===CI){")
    R("if(e.d.duel){e.t+=dtA;duAI(e,dtA);continue}","if(e.d.duel){const q47=wu47(e);e.t+=dtA*q47;duAI(e,dtA*q47);continue}")
    R("const RECK=['dens','ehp','edmg','esp','eldmg','elr','bhp','bdmg','xpm']","const RECK=['mdm','mhp','edm2','ehp2','ddm','dhp','bdm2','bhp2','wtm','setN','folN','rst','xpm']")
    R("for(const k of RECK)set[k]=SR(k);","for(const k of RECK)set[k]=S47(k);")
    R("for(const k of RECK)o[k]=SR(k);","for(const k of RECK)o[k]=S47(k);")
    R("const RECW={","const RECW={mhp:['잡몹 체력',.4],mdm:['잡몹 공격력',.2],ehp2:['정예 체력',.15],edm2:['정예 공격력',.15],dhp:['일기토 체력',.05],ddm:['일기토 공격력',.05],bhp2:['보스 체력',.15],bdm2:['보스 공격력',.1],wtm:['공격 예고 시간',-.3],")
    R("const ifr=r.set.ifr==null?3:r.set.ifr;","rm47(r.set,L,f=>{m*=f});const ifr=r.set.ifr==null?3:r.set.ifr;")
    R("{const N={dens:'몬스터 수',ehp:'몬스터 체력',edmg:'몬스터 공격력',esp:'몬스터 속도',eldmg:'정예 공격력',elr:'정예 비율',bhp:'보스 체력',bdmg:'보스 공격력',xpm:'경험치'},o=[];for(const k in N){const v=SR(k);if(v!==100)o.push(N[k]+' '+v+'%')}","{const o=rec47();")
    i=s.t.find("[['dens','몬스터 수");j=s.t.find("svMig();",i);assert s.t.count("[['dens','몬스터 수")==1 and 0<j-i<800;s.t=s.t[:i]+"st47Ui(db);"+s.t[j:]
    R("[['potm','체력 물약 드롭',0,300,10,'%',100],['potMax','물약 최대 보유',10,99,5,'개',50],['ifr','피격 후 무적',2,10,1,'초',3],['hudY','상단 UI 내리기',0,60,4,'px',20]]","[['potMax','물약 최대 보유',10,99,5,'개',50],['hudY','상단 UI 내리기',0,60,4,'px',20]]")
    R("const VER='v12.47.1';","const VER='v12.47.2';")
    R('PATCH=[\n {v:"v12.47.1",','PATCH=[\n {v:"v12.47.2",items:["👑 보스가 내 앞에 있을 때만 나를 가림 · 내가 보스 앞에 서면 내가 위에, 뒤에 서면 흐리게 비쳐 보임", "🐀 잡몹 떼: 70초마다 15마리 → 2분마다 6마리", "🔥 파괴의 길을 고를 때 사신의 돌격을 이미 배웠으면 +1", "⚙️ 설정을 세 묶음으로: 세트(동시 세트 수·부하 수·쉬는 시간) · 적(잡몹·정예·일기토·보스 공격력과 체력, 공격 예고 시간) · 나(물약 드롭·피격 후 무적·경험치) · 지금 난이도가 새 100% · 몬스터 수·정예 비율·속도는 뺌 · 기본값으로 버튼 · 예전 적 설정은 한 번 초기화"]},\n {v:"v12.47.1",')
