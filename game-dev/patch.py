# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.42 판은 'v12.42: 보스 공격 세 박자'. c42/v42.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.43 (HAN 01-01 20:43~20:48): 최종 보스 전멸 장판
    J=open(D+'/c43/v43.js').read().replace('__WP43__',open(D+'/art43/wp43.json').read())
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    R("cb41Tick();pk41();sk41Tick();","cb41Tick();pk41();sk41Tick();wp43Tick(dt);")
    R("function spawn(dt){if(G.test||(BF&&BF.rest>0))return;","function spawn(dt){if(G.test||(BF&&BF.rest>0)||G.wp43)return;")
    R("function pk41(){if(!G||G.over||G.test||","function pk41(){if(!G||G.over||G.wp43||G.test||")
    R("duZone(cx,cy);drawOil(1);","duZone(cx,cy);drawOil(1);wp43Under(cx,cy);")
    R("drawThunderTop(cx,cy);bg40Draw(cx,cy);","drawThunderTop(cx,cy);bg40Draw(cx,cy);wp43Top(cx,cy);")
    R("const VER='v12.42';","const VER='v12.43';")
    R('PATCH=[\n {v:"v12.42",','PATCH=[\n {v:"v12.43",items:["💥 맵 최종 보스의 전멸 장판: 체력 60%에서 한 번, 25%에서 두 번 연속 · 화면이 어두워지고 빛나는 원만 안전 · 2.5초 안에 들어가기 (두 번째는 2초) · 밖에 있으면 최대 체력의 50% (대시로는 못 버팀)", "🔥 초원은 불길, 🦴 묘지·검은 왕성은 뼈가시, ❄️ 냉기맵은 얼음 기둥 · 버티고 나면 보스가 지쳐 2초 빈틈"]},\n {v:"v12.42",')
