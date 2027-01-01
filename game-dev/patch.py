# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.37 판은 git log -- game-dev/patch.py ('v12.37: ...'). c37/v37.js, art37/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.37.1 (HAN 01-01 10:25 "조금만 움직여도 늘 같은 속도로"): 조이스틱 5px(.11) 넘으면 최고 속도. 엄지 그림·조준은 손가락 실제 위치 그대로
    R("if(JOY.active){mx=JOY.dx;my=JOY.dy}","if(JOY.active){const jl=Math.hypot(JOY.dx,JOY.dy);if(jl>.11){mx=JOY.dx/jl;my=JOY.dy/jl}}")
    R("const VER='v12.37';","const VER='v12.37.1';")
    R(' {v:"v12.37",items:[',' {v:"v12.37.1",items:["🕹️ 조이스틱을 조금만 밀어도 늘 같은 속도로 움직임"]},\n {v:"v12.37",items:[')
