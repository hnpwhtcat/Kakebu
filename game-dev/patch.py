# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.34 는 git show 143fc49:game-dev/patch.py, v12.35 는 git show e0bb477:game-dev/patch.py, v12.35.1 은 git show b3b3cd9:game-dev/patch.py
def run(s):
    R=s.rep;I=s.infn
    pass
