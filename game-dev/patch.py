# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.37.3 판은 'v12.37.3: hitting elites'. v12.37.2 판은 'v12.37.2: duel'. v12.37.1 판은 'v12.37.1: joystick'. v12.37 판은 git log -- game-dev/patch.py ('v12.37: ...'). c37/v37.js, art37/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    pass
