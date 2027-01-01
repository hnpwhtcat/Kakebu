# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.38 판은 'v12.38: frost burst'. c38/v38.js, art38/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.38.1 (HAN 01-01 16:00 "지금 고치고 갱신하자." "바로올려"): 지배 스킬은 저주를 걸지 않음. 대신 그 다섯 스킬 피해 +20%.
    # 보스 +40%는 예전처럼 (CXV===1 이던 스킬들: CXB)
    R("CXV={dpull:1,roar:1,piercespear:1,grasp:1,frost:1,rmark:2,curse:1,devour:1};","CXV={rmark:2,curse:1,devour:1},CXB={dpull:1,roar:1,piercespear:1,grasp:1,frost:1,curse:1,devour:1},CXD={dpull:1,roar:1,piercespear:1,grasp:1,frost:1,frshat:1};")
    R("if(CXV[SRC]===1&&e.d.boss)dmg*=1.4;","if(CXB[SRC]&&e.d.boss)dmg*=1.4;if(CXD[SRC])dmg*=1.2;")
    # 화염 폭발 화상도 +20% (화상은 SRC가 따로라 직접)
    R("if(ice){burnE(e,D*FRSH/3,3);continue}","if(ice){burnE(e,D*FRSH/3*1.2,3);continue}")
    R("끝까지 모으면 기절 ${V.st[i]}초 · 저주 1칸`","끝까지 모으면 기절 ${V.st[i]}초`")
    R("const VER='v12.38';","const VER='v12.38.1';")
    R(' {v:"v12.38",items:[',' {v:"v12.38.1",items:["⛓️ 지배 스킬(데스 풀·죽음의 포효·저주받은 창·심연의 손·서리 폭발)은 더 이상 저주를 걸지 않음 · 대신 피해 +20% · 지배는 멈추고 묶기, 저주는 쌓아서 터뜨리기"]},\n {v:"v12.38",items:[')
