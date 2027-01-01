# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.38.1 판은 'v12.38.1: control skills'. v12.38 판은 'v12.38: frost burst'. c38/v38.js, art38/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.38.2 (HAN 01-01 16:02 "헤이스트 이팩트는 예전에 쓰던거 그대로 쓰자"): 펫 헤이스트도 v12.36.3의 머리 위 fxH 그대로. 주인공 뒤 초록 바람(pet_fx 5번째 줄) 뺌
    R("if(P.hsT>G.t&&KLF.fxH&&P.hsS==null){","if(P.hsT>G.t&&KLF.fxH){")
    R("function pfDrawU(){if(P&&P.hsS!=null&&P.hsT>G.t&&!P.dead)pfB('hs'+[0,1,2,1][Math.floor(G.t*9)%4],P.x,P.y-9,1,Math.min(1,(P.hsT-G.t)/.5));","function pfDrawU(){")
    R("const VER='v12.38.1';","const VER='v12.38.2';")
    R(' {v:"v12.38.1",items:[',' {v:"v12.38.2",items:["💨 헤이스트 이펙트를 예전 것으로 되돌림 (주인공 뒤 초록 바람 삭제)"]},\n {v:"v12.38.1",items:[')
