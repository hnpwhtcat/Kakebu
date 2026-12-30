#!/bin/bash
# bash rollback.sh <커밋> [dry] : game 폴더를 그 커밋으로 되돌린다. 캐시 번호는 지금보다 1 올린다. 저장 데이터는 그대로.
# v12.32 = 2c4c07c · v12.31 = f5869b1 · v12.30 = 84b3015
set -e; cd /home/claude/kakebu; [ "$2" = dry ] || git pull -q --rebase
N=$(git show HEAD:game/sw.js | grep -o 'es-cache-v[0-9]*' | head -1 | grep -o '[0-9]*$'); git checkout -q "$1" -- game
sed -i "s/es-cache-v[0-9]*/es-cache-v$((N+1))/" game/sw.js
[ "$2" = dry ] && { git diff HEAD --stat -- game | tail -1; grep -o "es-cache-v[0-9]*" game/sw.js; git checkout -q HEAD -- game; exit; }
git add game; git commit -qm "game: roll back to $1"; git push -q origin HEAD:main
