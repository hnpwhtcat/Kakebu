# v12.35.1 밸런스. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# v12.34 는 git show 143fc49:game-dev/patch.py, v12.35 는 git show e0bb477:game-dev/patch.py
def run(s):
    R=s.rep;I=s.infn
    # 1. 정예는 닿기만 해서는 피해를 주지 않는다 (공격 피해는 그대로, 일반 몬스터는 그대로)
    R("if(e.dmg>0&&!D.hvw&&!D.boss&&!D.duel&&d<eR(e)+5&&","if(e.dmg>0&&!D.hvw&&!D.boss&&!D.duel&&!D.elite&&!e.elite&&d<eR(e)+5&&")
    # 2. 얼음 드레이크 숨결: 느려짐은 숨결이 끝난 뒤에 (맞았을 때만)
    R("hurtP(e.dmg*.4,false,e);if(P.angel<=0)P.slowT=Math.max(P.slowT||0,1*P.res)}}}\n    if(e.at>=e.ad)e.act=null}",
      "hurtP(e.dmg*.4,false,e);e.brHit=1}}}\n    if(e.at>=e.ad){e.act=null;if(e.brHit&&P.angel<=0&&!P.dead)P.slowT=Math.max(P.slowT||0,1*P.res);e.brHit=0}}")
    # 3. 천벌의 낙뢰: 피해 -40%, 데스나이트 추가 번개 +2 → +1
    R("thunder:{cd:[4,3.6,3.2,3.2,3],n:[2,3,3,4,4],m:[1.2,1.5,1.85,2.15,2.4],","thunder:{cd:[4,3.6,3.2,3.2,3],n:[2,3,3,4,4],m:[.72,.9,1.11,1.29,1.44],")
    R("for(let i=0;i<V.n[l]+(P.dkT>0?2:0);i++)","for(let i=0;i<V.n[l]+(P.dkT>0?1:0);i++)")
    # 4. 시체 폭발: 피해 -40%
    R("boneburst:{p:[.1,.12,.14,.17,.2],r:[24,30,36,42,48],m:[1,1.2,1.5,1.8,2.2],","boneburst:{p:[.1,.12,.14,.17,.2],r:[24,30,36,42,48],m:[.6,.72,.9,1.08,1.32],")
