# python3 release36.py v12.36 notes.json [dry]  (v12.35.4 patch.py + patch36.py, 그림 newassets + newassets36)  (notes.json = 패치노트 글 목록)
# 테스트판 내용을 저장소에 쓰고 VER·PATCH·그림 해시·sw.js 캐시 번호를 바꾼다. 커밋과 푸시는 따로.
import sys,json,re,glob,os,hashlib,shutil,subprocess
from build import syntax,R
from ph import S
import patch,patch36
def make():
    s=S(subprocess.run(['git','-C',R,'show','HEAD:game/index.html'],capture_output=True,text=True,check=True).stdout);patch.run(s);patch36.run(s);return s
v,n=sys.argv[1],json.load(open(sys.argv[2]));dry='dry' in sys.argv;G=R+'/game/';A=G+'assets/';h=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:8]
s=make();old=re.search(r"const VER='([^']+)';",s.t).group(1);assert v!=old
s.rep(f"const VER='{old}';",f"const VER='{v}';");s.rep("const PATCH=[\n","const PATCH=[\n {v:"+json.dumps(v)+",items:"+json.dumps(n,ensure_ascii=False)+"},\n")
new={}
for d in ['newassets','newassets36']:
    for f in (os.listdir(d) if os.path.isdir(d) else []):new[f]=d+'/'+f
m=re.search(r'const AVH=(\{.*?\});',s.t);H=json.loads(m.group(1))
for f in {os.path.basename(x) for x in glob.glob(A+'*.webp')}|{f for f in new if f.endswith('.webp')}:H[f[:-5]]=h(new.get(f,A+f))
s.t=s.t.replace(m.group(0),'const AVH='+json.dumps(H,separators=(',',':'))+';',1);s.t=re.sub(r'icons\.webp\?v=\w+','icons.webp?v='+H['icons'],s.t);syntax(s.t)
w=subprocess.run(['git','-C',R,'show','HEAD:game/sw.js'],capture_output=True,text=True,check=True).stdout
c=int(re.search(r'es-cache-v(\d+)',w).group(1));w=w.replace(f'es-cache-v{c}',f'es-cache-v{c+1}')
for f in new:
    if f'./assets/{f}' not in w and f.endswith('.webp'):k='"./assets/hand.webp';assert w.count(k)==1;w=w.replace(k,f'"./assets/{f}?v=0", '+k)
w=re.sub(r'\./assets/([a-z0-9]+)\.webp\?v=\w+',lambda m:f'./assets/{m.group(1)}.webp?v={H[m.group(1)]}',w)
miss=[x for x in re.findall(r'\./assets/([\w/]+\.\w+)',w) if not os.path.exists(A+x) and x not in new];assert not miss,miss
print(old,'->',v,'캐시',c,'->',c+1,'새 그림',list(new))
if not dry:
    for f,p in new.items():shutil.copy(p,A+f)
    open(G+'sw.js','w').write(w);open(G+'index.html','w').write(s.t);print('저장소에 씀. NOTES.md 도 고치고 커밋·푸시')
