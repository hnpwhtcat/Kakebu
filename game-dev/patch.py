# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.35.4 는 v12.36 에 묶여 함께 올라감(커밋 메시지 'game v12.36'의 game-dev/patch.py 이전 판: git log -- game-dev/patch.py)
def run(s):
    R=s.rep;I=s.infn
    pass
