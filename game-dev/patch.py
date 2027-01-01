# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.37.1 판은 'v12.37.1: joystick'. v12.37 판은 git log -- game-dev/patch.py ('v12.37: ...'). c37/v37.js, art37/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.37.2 (HAN 01-01 11:06 "좋아, 만들어", 11:07 "바로 올려줘"): 일기토(d.duel)·용사 파티(d.hero)는 입힌 피해로 변신 게이지.
    # 상대 체력(파티는 전원 합)의 40%를 깎으면 빈 게이지가 가득. 한 싸움에 게이지 한 번 분량까지. 변신 중엔 안 참. 보스는 그대로.
    R("function awkGain(v){",'''function dkDuG(e,v){if(!(v>0)||!P.s2un||P.dkT>0||P.dead||P.bare||P.riseT>0)return;const F=e.d.hero?HPV:DU;if(!F||(F.awkA||0)>=100)return;
 if(!(F.awkM>0))F.awkM=e.d.hero?(E.filter(o=>o.d.hero&&!o.dead).reduce((a,o)=>a+(o.max||0),0)||e.max):e.max;
 const a=Math.min(100-(F.awkA||0),v/(F.awkM*.4)*100);F.awkA=(F.awkA||0)+a;P.awkG=Math.min(100,(P.awkG||0)+a);if(P.awkG>=100&&!P.dkRdy){P.dkRdy=1;TX.push({x:P.x,y:P.y-36,v:'💀 데스나이트 준비',t:0,col:'#ff4050'});sfx('k_spark')}}
function awkGain(v){''')
    R("}e.hp-=dmg;if(d.boss&&e.hp>0&&e.pbo)pbHit(e,dmg);","}if(d.duel||d.hero)dkDuG(e,Math.min(dmg,Math.max(0,e.hp)));e.hp-=dmg;if(d.boss&&e.hp>0&&e.pbo)pbHit(e,dmg);")
    R("const VER='v12.37.1';","const VER='v12.37.2';")
    R(' {v:"v12.37.1",items:[',' {v:"v12.37.2",items:["💀 일기토·용사 파티에서는 상대에게 입힌 피해로도 데스나이트 게이지가 참 (상대 체력 40%를 깎으면 가득, 한 싸움에 한 번)"]},\n {v:"v12.37.1",items:[')
