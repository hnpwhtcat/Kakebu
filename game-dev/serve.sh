#!/bin/bash
# 테스트판 8132, 저장소의 게임 8123. 턴이 바뀌면 꺼지니 그때마다 다시 실행.
s(){ curl -s --noproxy localhost -m 3 -o /dev/null http://localhost:$1/index.html || (cd $2 && setsid nohup python3 -m http.server $1 >/dev/null 2>&1 </dev/null &); }
s 8132 /home/claude/t32; s 8136 /home/claude/t36; s 8123 /home/claude/kakebu/game; sleep 1
