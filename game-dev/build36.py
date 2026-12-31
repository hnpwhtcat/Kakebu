# python3 build36.py : HEAD + patch.py(v12.35.4) + patch36.py -> /home/claude/t36 (8136)
import subprocess,re,shutil,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ph import S
import patch,patch36
from build import syntax
R='/home/claude/kakebu';T='/home/claude/t36'
s=S(subprocess.run(['git','-C',R,'show','HEAD:game/index.html'],capture_output=True,text=True,check=True).stdout);patch.run(s);patch36.run(s);syntax(s.t)
os.makedirs(T,exist_ok=True);shutil.copytree(R+'/game/assets',T+'/assets',dirs_exist_ok=True);shutil.copy(R+'/game/sw.js',T)
for d in ['newassets','newassets36']:
    for f in os.listdir(d) if os.path.isdir(d) else []:shutil.copy(d+'/'+f,T+'/assets/'+f)
open(T+'/index.html','w').write(s.t);print('v12.36 테스트판 완성, 문법 ok')
