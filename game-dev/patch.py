# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.41 판은 'v12.41: 연속 처치'. c41/v41.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.42 (HAN 01-01 20:40~20:42): 콤보 50 · 진행도 따라 강해지는 몹 · 보스 공격 세 박자
    J=open(D+'/c42/v42.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    R("function cbQ(){return Math.min(20,P.comboN||0)}","function cbQ(){return Math.min(50,P.comboN||0)}")
    R("P.pa=(1+.005*cbQ())","P.pa=(1+.002*cbQ())")
    R("P.ma=(1+.005*cbQ())","P.ma=(1+.002*cbQ())")
    R("/(1+.01*cbQ());","/(1+.004*cbQ());")
    R("*(1+.01*cbQ());","*(1+.004*cbQ());")
    R("if((P.comboN||0)>=10)v*=1.5;","if((P.comboN||0)>=30)v*=1.5;")
    R("cb.style.color=P.comboN>=20?'#ff4a3a':P.comboN>=10?'#ffb840':'#ffe9a0';","cb.style.color=P.comboN>=50?'#ff4a3a':P.comboN>=30?'#ffb840':'#ffe9a0';")
    R("if(G&&G.bossK){const k=1+.25*G.bossK;e.hp*=k;e.max*=k;e.dmg*=k}","if(G&&G.bossK){const k=1+.25*G.bossK;e.hp*=k;e.max*=k;e.dmg*=k}{const k42=pr42(e);if(k42>1){e.hp*=k42;e.max*=k42;e.dmg*=k42;e.pr42=k42}}")
    R("function bossWu(e,dt,dx,dy){const A=BWA[e.type];if(!A||e.illu)return;","function bossWu(e,dt,dx,dy){const A=BWA[e.type];if(!A||e.illu)return;bw42Re(e);")
    R("if(!e.bwOn){e.bwOn=1;const a=Math.atan2(dy,dx),W=Math.max(c[2],e.hitAt);e.bwf=dx<0?-1:1;e.bw=[e.x+Math.cos(a)*c[0],e.y+8+Math.sin(a)*c[0]*.6,c[1]];WARN.push(e.bwW={k:'c',x:e.bw[0],y:e.bw[1],r:c[1],t:0,life:W,col:'#ff3030',own:e});e.bwS=1-e.hitAt/W}","if(!e.bwOn){e.bwOn=1;bw42(e,c,dx,dy)}")
    R("else if(e.bwOn){e.bwOn=0;if(!e.act&&e.bwW)e.bwW.t=99}}","else if(e.bwOn){e.bwOn=0;bw42End(e);if(!e.act&&e.bwW)e.bwW.t=99}}")
    R("WARN.push(e.bwW={k:'c',x:e.jx,y:e.jy+10,r:44,t:0,life:.6,col:'#ff3030',own:e});e.bw=[e.jx,e.jy+10,44]","WARN.push(e.bwW={k:'c',x:e.jx,y:e.jy+10,r:44,t:0,life:.6,col:'#ff3030',own:e,k42:1,big42:1});e.bw=[e.jx,e.jy+10,44];e.bwK='j'")
    R("const bwIn=e=>e.bw&&Math.hypot(P.x-e.bw[0],(P.y+8-e.bw[1])/.6)<e.bw[2]*1.15+2;","const bwIn=e=>e.bw&&(e.bwK==='q'?bw42Cone(e):Math.hypot(P.x-e.bw[0],(P.y+8-e.bw[1])/.6)<e.bw[2]*1.15+2);")
    R("if(!bo39(o)||o.dead||w.life>2.2)continue;","if(!bo39(o)||o.dead||w.life>2.2||(w.k42&&!w.big42))continue;")
    R("{cb41Hit();const so=src||P.ebO||null;","{cb41Hit();const so=src||P.ebO||null;if(so&&so.b42T>G.t&&so.b42M)dmg*=so.b42M;")
    R("const VER='v12.41';","const VER='v12.42';")
    R('PATCH=[\n {v:"v12.41",','PATCH=[\n {v:"v12.42",items:["🔥 콤보는 50에서 최대 (하나당 공격력 +0.2% · 공격 속도 +0.4% · 이동 속도 +0.4%, 최대치는 그대로) · 죽음 게이지 1.5배는 30콤보부터 · 50이면 숫자가 붉게", "📈 진행도 30%부터 몹과 정예가 점점 강해짐: 끝에는 체력·공격력 +40% (보스·일기토·용사 파티는 그대로)", "⚡ 보스 기본 공격이 세 가지: 빠른 공격(0.4초, 앞쪽 좁은 부채꼴, 약함, 가끔 두 번) · 보통 공격 · 큰 공격(1.2초, 1.4배 넓은 원, 데미지 +50%)", "👑 보스 빈틈은 큰 공격을 피했을 때만 · 고유 큰 기술은 예고가 길고 범위가 넓어짐"]},\n {v:"v12.41",')
