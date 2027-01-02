# python3 release362.py [dry] : v12.37 테스트판(patch.py + c37/v37.js)을 저장소 game/ 에 씀. VER·PATCH 는 patch.py 23) 에 있음.
# 그림 newassets/*.webp → assets, 소리 newsnd/*.mp3 → assets/snd, AVH 해시(그림·'snd/이름'), kn36/sc36 ?v, sw.js 캐시 +1 과 새 파일. 커밋·푸시는 따로.
import sys,json,re,glob,os,hashlib,shutil,subprocess
from build import syntax,R,make
dry='dry' in sys.argv;G=R+'/game/';A=G+'assets/';h=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:8]
s=make();t=s.t
new={f:'newassets/'+f for f in os.listdir('newassets') if f.endswith('.webp')}
snd={f:'newsnd/'+f for f in os.listdir('newsnd') if f.endswith('.mp3')}
m=re.search(r'const AVH=(\{.*?\});',t);H=json.loads(m.group(1))
for f in {os.path.basename(x) for x in glob.glob(A+'*.webp')}|set(new):H[f[:-5]]=h(new.get(f,A+f))
for f in snd:H['snd/'+f[:-4]]=h(snd[f])
t=t.replace(m.group(0),'const AVH='+json.dumps(H,separators=(',',':'))+';',1)
t=re.sub(r'icons\.webp\?v=\w+','icons.webp?v='+H['icons'],t)
for a,b in (('kn36','kn1'),('sc36','sc1'),('hv36','hv1'),('dkwns','ns1'),('ln37','ln1'),('pf37','pf1'),('ib38','ib1'),('tg39','tg1'),('bg40','bg1'),('wp43','wp1'),('gv44','gv1')):t=t.replace(f'{a}.webp?v={b}',f'{a}.webp?v='+H[a])
syntax(t)
w=subprocess.run(['git','-C',R,'show','HEAD:game/sw.js'],capture_output=True,text=True,check=True).stdout
c=int(re.search(r'es-cache-v(\d+)',w).group(1));w=w.replace(f'es-cache-v{c}',f'es-cache-v{c+1}')
k='"./assets/hand.webp';assert w.count(k)==1
for f in new:
    if f'./assets/{f}' not in w:w=w.replace(k,f'"./assets/{f}?v=0", '+k)
for f in sorted(snd):
    if f.startswith('mus_') or f in('march_drums.mp3','wind_hall.mp3'):continue
    if f'./assets/snd/{f}' not in w:w=w.replace(k,f'"./assets/snd/{f}?v={H["snd/"+f[:-4]]}", '+k)
w=re.sub(r'\./assets/([a-z0-9]+)\.webp\?v=\w+',lambda m:f'./assets/{m.group(1)}.webp?v={H[m.group(1)]}' if m.group(1) in H else m.group(0),w)
miss=[x for x in re.findall(r'\./assets/([\w/]+\.\w+)',w) if not os.path.exists(A+x) and os.path.basename(x) not in new and os.path.basename(x) not in snd];assert not miss,miss
print(re.search(r"const VER='([^']+)'",t).group(1),'캐시',c,'->',c+1,'그림',sorted(new),'소리',len(snd))
if not dry:
    for f,p in new.items():shutil.copy(p,A+f)
    os.makedirs(A+'snd',exist_ok=True)
    for f,p in snd.items():shutil.copy(p,A+'snd/'+f)
    open(G+'sw.js','w').write(w);open(G+'index.html','w').write(t);print('저장소에 씀')
