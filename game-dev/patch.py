# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# v12.36.3: 수확 낫 크기만.
# 올린 뒤에는 run 안을 비운다. v12.36.2 판은 git log -- game-dev/patch.py ('game-dev: v12.36.2 sources'). c362/hv.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    J=open(D+'/c362/hv.js').read()
    import re
    # v12.36.3: 수확 낫 크기 (HVS) - 게임에 들어간 hv.js 부분을 새 값으로
    for a,b in (("hvBlit((c.k===2?'e':'n')+i,c.a,.5,al,c.k===2,false)","hvBlit((c.k===2?'e':'n')+i,c.a,HVS.blade,al,c.k===2,false)"),
                ("hvBlit('t'+tk,tr-90,.43,al*f,false,mir)","hvBlit('t'+tk,tr-90,HVS.trail,al*f,false,mir)"),
                ("lc.arc(0,0,160,R(a0),R(a1+.4),false)","lc.arc(0,0,HVS.R*1.25,R(a0),R(a1+.4),false)"),
                ("R=120*Math.min(1.3,P.area||1)","R=HVS.R*Math.min(1.3,P.area||1)"),
                ("f.f[0]==='b'?.26:.34,1-k*k","f.f[0]==='b'?.22:.26,1-k*k"),
                ("let HV=null;","let HV=null;\n/* 크기 (v12.36.3): 폰 세로 화면(보이는 폭 약 180)에서 옆으로 휘둘러도 낫 머리가 화면 안 · 낫 끝까지 약 80 (주인공 키의 약 1.8배) · 잔상 바깥 끝과 맞는 범위도 낫 머리 거리 */\nconst HVS={blade:.31,trail:.48,R:80};")):R(a,b)
    R("const VER='v12.36.2';","const VER='v12.36.3';")
    R('const PATCH=[\n {v:"v12.36.2",','const PATCH=[\n {v:"v12.36.3",items:["🌙 수확: 폰 화면에서 옆으로 휘둘러도 낫 머리와 날이 다 보이도록 낫 크기를 맞춤 · 잔상과 맞는 범위도 낫 끝에 맞춤"]},\n {v:"v12.36.2",')
