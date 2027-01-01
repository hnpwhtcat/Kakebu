# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.38.2 판은 'v12.38.2: pet haste'. v12.38.1 판은 'v12.38.1: control skills'. v12.38 판은 'v12.38: frost burst'. c38/v38.js, art38/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.38.3 (HAN 01-01 17:06 "굿 바로 적용갱신올리자"): 저주 스킬 하나당 모든 공격이 2% 확률로 저주 1칸 (적마다 1초에 한 번).
    # 제외: 스스로 저주를 거는 저주 스킬(표식·망자의 길·영혼 포식·숨결·안개·아가리·수확), 저주 폭발, 화상·독·출혈, 동료·펫
    R("crsAdd(e,CXV[SRC])}\n return true;\n}\nfunction dropXP","crsAdd(e,CXV[SRC])}\n if(!e.dead&&P.fam&&P.fam.x>0&&!CXN[SRC]&&G.dmgSrc!=='burn'&&!(e.cxP>G.t)&&Math.random()<.02*P.fam.x){e.cxP=G.t+1;crsAdd(e,1)}\n return true;\n}\nfunction dropXP")
    R("CXV={rmark:2,curse:1,devour:1},","CXV={rmark:2,curse:1,devour:1},CXN={rmark:1,curse:1,devour:1,breath:1,dfog:1,maw:1,scythe:1,cburst:1,burn:1,poison:1,bleed:1,companion:1,pika:1,wolf:1,togepi:1,grulok:1},")
    R("['저주가 2배 오래감','저주 폭발 범위 1.25배']","['저주가 2배 오래감','저주 폭발 범위 1.25배','저주 스킬 하나당: 모든 공격이 2% 확률로 저주 1칸']")
    R("<b>${n}</b>${n>=4?' ★★':n>=2?' ★':''}","<b>${n}</b>${n>=4?' ★★':n>=2?' ★':''}${k==='x'&&n>0?' <small>(모든 공격 저주 '+2*n+'%)</small>':''}")
    R("const VER='v12.38.2';","const VER='v12.38.3';")
    R(' {v:"v12.38.2",items:[',' {v:"v12.38.2",items:[',1)
    R(' {v:"v12.38.2",items:[',' {v:"v12.38.3",items:["💀 저주 스킬 하나당 모든 공격(기본 공격·지배·파괴 스킬 포함)이 2% 확률로 저주 1칸 (다섯 개면 10%) · 같은 적에게는 1초에 한 번까지"]},\n {v:"v12.38.2",items:[')
