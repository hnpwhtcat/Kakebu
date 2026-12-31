# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.36.1 판은 git log -- game-dev/patch.py ('game-dev: v12.36.1 sources'). c361/cin.js 도 그때 게임에 들어감.
# v12.36.2 (HAN 12-31 "만들어", "좋아"): 사신의 낫 → 수확 (c362/hv.js, 그림 art36/harvest36.py → hv36.webp, 칼 숨김 art36/nosword36.py → dkwns.webp)
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    J=open(D+'/c362/hv.js').read().replace('__HV36__',open(D+'/art36/hv36.json').read()).replace('__DKNS__',open(D+'/art36/dkns.json').read())
    R("const SNDG=[","\n"+J+"\nconst SNDG=[")
    # 수치는 여기 한곳 (HAN 확정: Lv5 1타 300%, 2타 400% x (1 + 0.5 x 저주 칸), 쿨 13~9초, Lv1~4 는 예전 낫 비율)
    R("scythe:{cd:[13,12,11,10,9],m:[3.2,3.8,4.6,5.5,6.5],L:[55,58,62,66,70]},","scythe:{cd:[13,12,11,10,9],a:[1.48,1.75,2.12,2.54,3],b:[1.97,2.34,2.83,3.38,4],cx:.5},")
    R("if(id==='scythe'){useScy(cg,aim);return}","if(id==='scythe'){useHv(cg,aim);return}")
    R("scyUpd(dt);","hvUpd(dt);")
    R("drawLunge();drawScy()}","drawLunge();hvDraw();hvFxAll()}")
    R("drawECH(cx,cy,0);drawAbUnder(cx,cy);drawBW(cx,cy);","drawECH(cx,cy,0);drawAbUnder(cx,cy);drawBW(cx,cy);hvDrawU();")
    R("P.atkT=0;if(P.scyB)scySweep(tg);","P.atkT=0;")
    R("if(id==='scythe'&&SCY&&SCY.st!=='back'&&P.dkT>0){if(!P.jmp){scyRecall(1);updSkillBtns()}return}","if(id==='scythe'&&HV&&HV.k===0&&HV.wait>G.t&&P.dkT>0){hvNext();updSkillBtns();return}")
    R("id==='scythe'?!!(SCY&&SCY.st!=='back'):","id==='scythe'?!!(HV&&HV.k===0&&HV.wait>G.t):")
    # 낫이 나와 있는 동안 데스나이트의 칼을 숨김 (칼만 지운 cast 자세)
    R("function kFrameBy(t,name){if(t===1){","function kFrameBy(t,name){if(t===1&&P.hvHide>G.t&&ASSET.dkwns&&typeof DKNS!=='undefined'){const p=dkP()||'b',f=DKNS[p]&&DKNS[p]['cast'+(Math.floor((G.t*12))%8)];if(f)return f}if(t===1){")
    # 낫 회전 반복음 없앰
    a=s.t.find("setInterval(()=>{const on=!!(typeof SCY!=='undefined'");b=s.t.find("},150);",a)+7;R(s.t[a:b],"")
    R("['scys','skill','낫 회전','s:scythe_spin'],['scyc','skill','낫 받기','s:scythe_catch'],","['scys','skill','수확 1타','s:hv1'],['scyc','skill','수확 2타','s:hv2'],")
    R("SNDF.xpg=['coin'];","SNDF.xpg=['coin'];SNDF.hv1=['dash_slash'];SNDF.hv2=['scythe_catch'];")
    R("scythe:{t:'b',n:'사신의 낫',i:'',d:'낫을 앞으로 던져 지나간 적을 베고 저주 1칸을 건다.<br>· 끝에서 3초 동안 돌며 계속 벤다<br>· 데스나이트: <b>다시 누르면 그 순간 내 위치로 불러들이며, 저주 1칸마다 더 세게 벤다</b> (저주는 남음) · 해골일 때는 저절로 돌아옴<br>· 낫을 받으면 다음 기본 공격이 크게 휩쓴다<br>· 누르면 가까운 적, 끌면 원하는 방향'},",
      "scythe:{t:'b',n:'수확',i:'',d:'큰 낫으로 앞을 크게 한 번 쓸어, 맞은 적 모두에게 저주 1칸을 건다.<br>· 쓰는 동안에도 움직일 수 있음 · 누르면 가까운 적 쪽, 끌면 원하는 방향<br>· 데스나이트: <b>3초 안에 다시 누르면 강화된 낫이 되돌아 벤다 · 저주 1칸마다 피해 +50%</b> (저주는 남음)<br>· 한 마리에게는 플레임 슬래시보다 약하고, 저주를 쌓아 둔 무리에 강함'},")
    R("case 'scythe':return `마나 30 · 쿨타임 ${V.cd[i]}초 · 거리 ${V.L[i]} · 피해 ${pc(V.m[i])} · 저주 1칸`;","case 'scythe':return `마나 30 · 쿨타임 ${V.cd[i]}초 · 1타 ${pc(V.a[i])} · 저주 1칸 · 2타(데스나이트) ${pc(V.b[i])}, 저주 1칸마다 +50%`;")
    R("const VER='v12.36.1';","const VER='v12.36.2';")
    R('const PATCH=[\n {v:"v12.36.1",','const PATCH=[\n {v:"v12.36.2",items:["🌙 사신의 낫 → 수확: 던지지 않고 큰 낫으로 앞을 크게 쓸어 맞은 적 모두에게 저주 1칸 · 쓰는 동안 움직일 수 있음", "💀 데스나이트: 3초 안에 다시 누르면 강화된 낫이 되돌아 벰 · 저주 1칸마다 피해 +50% (저주는 남음) · 휘두르는 동안 칼은 숨고 끝나면 바로 돌아옴", "⚖️ 피해: Lv5 1타 300%, 2타 400% · 한 마리에게는 플레임 슬래시보다 약하고 저주가 쌓인 무리에 강함"]},\n {v:"v12.36.1",')
