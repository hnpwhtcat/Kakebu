# 순서: python3 codex/data.py (8123 서버 필요) -> codex/gen.py 의 글 고치기 -> python3 codex/pub.py -> python3 codex/shot2.py -> 아티팩트 갱신
import re,base64,subprocess
print(subprocess.run(['python3','codex/gen.py'],capture_output=True,text=True).stdout[-90:])
import os;os.makedirs('codex/pub',exist_ok=True)
s=open('codex/out/index.html',encoding='utf8').read()
b=lambda d,m='png':f'data:image/{m};base64,'+base64.b64encode(d).decode()
s=re.sub(r'img/(\w+)\.png',lambda m:b(open('codex/knb.png' if m.group(1)=='knight' else f'codex/out/img/{m.group(1)}.png','rb').read()),s)
s=re.sub(r'http://localhost:8123/(assets/icons\.webp)[^")]*',lambda m:b(open('/home/claude/kakebu/game/'+m.group(1),'rb').read(),'webp'),s)
s=s.replace('(트리 길동무로 연장)','')
k='<b>👑 주력</b>';assert s.count(k)==1
if 'alt="파괴, 지배, 저주 데스나이트"' not in s:s=s.replace(k,f'<img src="{b(open("codex/kn3.png","rb").read())}" alt="파괴, 지배, 저주 데스나이트" style="width:100%;max-width:360px;image-rendering:pixelated;margin-bottom:8px">'+k)
open('codex/pub/index.html','w',encoding='utf8').write(s);q=re.sub(r'data:image[^"\')]+','D',s);print(len(s),re.findall('v[0-9.]+ 기준',q))
