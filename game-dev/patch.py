# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.48.1 판은 'v12.48.1: 대시 충전 NaN 고침, 죽음의 기운 긴 막대, 붉은 가장자리 절반'. c481/v481.js 도 그때 게임에 들어감.
import os
D=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    # v12.49 (HAN 01-02 17:51~18:06 "응! 섞자!! 굿굿굿", "응. 잡몹이나 정예도…", "자잘한 버그없게하자")
    J=open(D+'/c49/v49.js').read()
    R("\n$('statBtn').onclick=()=>statPanel();","\n"+J+"\n$('statBtn').onclick=()=>statPanel();")
    # 죽음의 기운: 맞으면 두 배(잃은 체력 100 = 100%), 한 번에 최대 50%
    R("const DB48={drain:.5,","const DB48={drain:1,")
    R("const v=d*DB48.drain*(tel?2:1)*(P.hpW?.85:1);","const v=Math.min(50,d*DB48.drain*(tel?2:1)*(P.hpW?.85:1));")
    R("db48Tick(dt);db48Bar();","db48Tick(dt);db48Bar();v49Tick(dt);")
    R("if(r35x!==false)h48(e,w471,b40,s39);","if(r35x!==false){h48(e,w471,b40,s39);G.h49=G.t}")
    # 지배 병사
    R("kill(e){k48(e);","kill(e){k48(e);k49(e);")
    R("STM2=null;LSB=[];","STM2=null;SOL49=[];HZ49=[];BPC49=null;FRB=[];LSB=[];")
    R("FRB=FRB.filter(b=>G.t-b.t0<.4)","FRB=FRB.filter(b=>G.t>=b.t0&&G.t-b.t0<.4)")
    R("for(const k of SKL)list.push({isK:k,y:k.y});","for(const k of SKL)list.push({isK:k,y:k.y});for(const s of SOL49)if(onScreen(s.x,s.y,40))list.push(s);")
    R("if(id==='roar'){P.zPul=Math.max(P.zPul||0,.5);","if(id==='roar'){sl49Roar();P.zPul=Math.max(P.zPul||0,.5);")
    R("arApply();famSet();\n;if(P.fbl==='atk')","arApply();famSet();\n;if(P.main==='c'&&G&&!G.test){P.pa*=V49.solK;P.ma*=V49.solK};if(P.fbl==='atk')")
    # 보스 연속기
    R("function wp43Under(cx,cy){const W=WP;","function wp43Under(cx,cy){bp49Under(cx,cy);const W=WP;")
    R("if(so.b42T>G.t&&so.bwK)p=so.bwK==='b'||so.bwK==='h'||so.bwK==='j'?32:10;","if(so.b42T>G.t&&so.bwK)p=so.bwK==='p49'?(so.p49p||20):so.bwK==='b'||so.bwK==='h'||so.bwK==='j'?32:10;")
    # 저주: 저절로 발동
    R("G.cxN=(G.cxN||0)+1;if(CXF.length<14)","G.cxN=(G.cxN||0)+1;cx49(X,Y);if(CXF.length<14)")
    R("if(m.t<.24){m.x=P.x+c*d;m.y=P.y-5+s*d}","if(m.t<.24){m.x=(m.fx49?m.sx:P.x)+c*d;m.y=(m.fx49?m.sy+1:P.y-5)+s*d}")
    R("n++;(SRC='maw',hitE)(e,m.d,P.x,P.y,0)","n++;(SRC=m.fx49?'cx49':'maw',hitE)(e,m.d,m.fx49?m.sx:P.x,m.fx49?m.sy:P.y,0)")
    # 파괴: 불바다 / 불꽃 검
    R("function flBoom(x,y){const V=SKV.flame,l=(P.subs.flame||1)-1,R=24*P.area,","function flBoom(x,y,big){const V=SKV.flame,l=(P.subs.flame||1)-1,R=24*P.area*(big?1.4:1),")
    R("hitE)(e,B*V.im[l]*1.1*bfac(e),x,y,40)","hitE)(e,B*V.im[l]*1.1*(big?2:1)*bfac(e),x,y,40)")
    R("if(P.flN>=3){P.flN=0;flBoom(fh.x,fh.y)}","if(P.flN>=3){P.flN=0;flBoom(fh.x,fh.y,1);fg47(1);G.fl49B=(G.fl49B||0)+1}")
    R("*(BP?1.4:1)*1,P.x,P.y,c?120:W.kb,true,c)","*(BP?1.4:1)*(P.flW==='B'&&P.flHot>G.t?1.4:1),P.x,P.y,c?120:W.kb,true,c)")
    R("dmg=B*V.m[l]*(1+.5*cg)*(l>=4?1.15:l>=3?1.1:1);P.slT=0;","dmg=B*V.m[l]*(1+.5*cg)*(l>=4?1.15:l>=3?1.1:1)*(P.flW==='A'?.7:1);P.slT=0;")
    R("{const W=P.flW==='A',full=cg>=.95;if(W||full){","{const W=P.flW==='A',full=cg>=.95;if(W||full&&P.flW!=='B'){")
    R("life:W?(full?4.5:3):2.2","life:W?(full?6:4.5):2.2")
    R("dps:B*V.b[l]*1.5,id})}}}}","dps:B*V.b[l]*1.5*(W?FG49:1),id})}}}}")
    R("FIREG.push({x,y:y-4,t:0,life:3.2,tick:0,dps:F.b*1.5,id})","FIREG.push({x,y:y-4,t:0,life:3.2,tick:0,dps:F.b*1.5*FG49,id})")
    R("(SRC='flame',hitE)(e,g.dps*.35,g.x,g.y,0)","(SRC='flame',hitE)(e,g.dps*.35*(e.d.boss&&P.flW==='A'?.4:1),g.x,g.y,0)")
    R("function flPillar(p,w){const F=p.F,","function flPillar(p,w){if(P.flW==='B'){fl49Strike(p,w);return}const F=p.F,")
    R("(SRC='lunge',hitE)(e,fn46Dmg()*bfac(e),P.x,P.y,60)","(SRC='lunge',hitE)(e,fn46Dmg()*bfac(e)*fl49Fin(e),P.x,P.y,60)")
    # 기록
    R("+' | 늘어난 경고 고리에서 맞음 '+(G.w48N||0)+'번');","+' | 늘어난 경고 고리에서 맞음 '+(G.w48N||0)+'번');L.push(rec49());")
    R("const VER='v12.48.1';","const VER='v12.49';")
    R('PATCH=[\n {v:"v12.48.1",','PATCH=[\n {v:"v12.49",items:["🔥 파괴 · 플레임 슬래시 3레벨 갈래를 확 나눔: 불바다는 땅에 오래 타는 불 (직접 베는 피해 -30%, 돌격 길에도 불, 죽으면 옮겨붙음) · 불꽃 검은 땅에 불 없음, 10초 동안 기본 공격 +40%, 세 번째마다 큰 폭발과 돌격 게이지 +1, 불타는 적에게 마무리를 쓰면 +50%, 데스나이트 3타는 한 놈에게 내려찍기", "💀 저주 · 저주가 터질 때 2% 확률로 고르지 않은 쪽(아가리면 수확, 수확이면 아가리)이 그 자리에서 저절로 (10초에 한 번)", "⛓️ 지배 · 멈춘 채로 쓰러뜨린 적이 푸른 내 병사로 일어남 (최대 4명, 20초 · 정예는 한 명, 다음 정예까지) · 방패병은 앞에, 궁수는 뒤에 · 포효를 쓰면 병사들이 한 놈에게 돌격 · 내 공격력 -12%", "🩸 죽음의 기운 · 맞으면 두 배로 줄어듦 (경고 공격 한 방이면 절반 가까이, 한 번에 최대 50%) · 마지막으로 때리고 3초가 지나면 1초에 2%씩 빠짐 (적이 없거나 장면 중에는 멈춤, 10%까지만)", "👑 보스 · 새 공격 모양 다섯 가지 (도넛·반쪽·십자→X·줄무늬·따라오는 원)를 두세 개 이어서 씀 · 가끔 엇박 · 체력 절반부터 한 번 더 길어지고 바닥에 위험한 자리가 남음 · 보스마다 특기 (바르굴 도약 십자, 바알로크 불의 벽, 묘지기 무덤 손, 망자의 왕 병사 일으키기, 몰락한 영웅 반격 자세, 리치 얼음 나선) · 연속기를 다 버티면 빈틈", "📏 크기 · 사람 모습 보스(바르굴·묘지기·망자의 왕·몰락한 영웅·리치)는 주인공의 1.6배로 줄임 · 사람형 몹·정예는 주인공과 같거나 조금 크게 · 골렘과 괴물은 크게 · 바알로크·젖소의 황제·떠돌이 검귀는 그대로", "🛠️ 한 판을 끝내고 같은 창에서 다음 판을 시작하면 서리 폭발 그림 때문에 화면 그리기가 멈추던 문제 고침"]},\n {v:"v12.48.1",')
