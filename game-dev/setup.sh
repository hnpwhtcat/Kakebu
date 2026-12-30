#!/bin/bash
# 새 환경에서 한 번만. 도구들이 /home/claude/work, /home/claude/kakebu, /home/claude/t32 경로를 쓰므로 맞춰 준다.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; REPO="$(dirname "$HERE")"
mkdir -p /home/claude/t32
[ -e /home/claude/kakebu ] || ln -s "$REPO" /home/claude/kakebu
[ -e /home/claude/work ] || ln -s "$HERE" /home/claude/work
cp -r "$REPO/game/." /home/claude/t32/
cd "$HERE" && { [ -d node_modules/acorn ] || npm install --silent; }
python3 -c "import playwright,PIL,numpy,scipy" 2>/dev/null || pip install --break-system-packages -q playwright pillow numpy scipy
[ -x /usr/bin/google-chrome ] || echo "크롬 없음: ptestN.py 의 executable_path 를 이 환경의 크로미움 경로로 바꾼다 (playwright install chromium)"
bash "$HERE/serve.sh"; echo "준비 끝"
