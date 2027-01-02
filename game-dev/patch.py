# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.48 판은 'v12.48: ...'. c48/v48.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.48.1 (HAN 01-02 17:29 "대시가 안써져", 17:30 "긴 막대로 보여주는것도 넣고, 지금 숫자도 그대로 남겨")
    J=open(D+'/c481/v481.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    # 1. 대시 충전 시계가 처음부터 비어 있으면(NaN) 다시 안 참 → 고침 + 판 시작에 가득
    R("if(P.dashChg<dMax()){P.dashRT=Math.min(P.dashRT,dCd());","if(P.dashChg<dMax()){P.dashRT=Math.min(isFinite(P.dashRT)?P.dashRT:dCd(),dCd());")
    R("P.dkFlt=null;P.dkT=DKK48;P.dkDur=DKK48;P.dkVs=1}","P.dkFlt=null;P.dkT=DKK48;P.dkDur=DKK48;P.dkVs=1;P.dashChg=dMax();P.dashRT=dCd();P.dashCd=0}")
    R("if(P.dashChg>=dMax())P.dashRT=dCd();P.dashChg--;startDash()}","if(P.dashChg>=dMax()||!isFinite(P.dashRT))P.dashRT=dCd();P.dashChg--;startDash()}")
    R("if(P.dashChg>=dMax())P.dashRT=dCd();P.dashChg--;\n startDash();","if(P.dashChg>=dMax()||!isFinite(P.dashRT))P.dashRT=dCd();P.dashChg--;\n startDash();")
    # 2. 긴 막대 · 3. 붉은 가장자리 절반
    R("pz47Tick();mp47Ui();db48Tick(dt);","pz47Tick();mp47Ui();db48Tick(dt);db48Bar();")
    R("const op=low?.6+.15*Math.sin(G.t*4):0;","const op=low?.3+.08*Math.sin(G.t*4):0;")
    R("function dk48Back(){P.sk48=0;","function dk48Back(){P.gzAdd=0;P.emAdd=0;P.roAdd=0;P.sk48=0;")
    R("const VER='v12.48';","const VER='v12.48.1';")
    R('PATCH=[\n {v:"v12.48",','PATCH=[\n {v:"v12.48.1",items:["💨 대시가 몇 번 쓰고 나면 다시 안 차던 버그 고침 (망령의 질주가 있을 때)", "💀 죽음의 기운을 체력 바 밑에 긴 막대로도 보여줌 (왼쪽 숫자는 그대로) · 30% 아래면 붉게, 해골일 때는 뼈색으로 다시 참 · 화면 가장자리 붉은빛은 더 연하게"]},\n {v:"v12.48",')
