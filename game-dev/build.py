# python3 build.py : 저장소 HEAD 의 게임 + patch.py -> 테스트판 /home/claude/t32 (저장소는 안 건드림)
import subprocess,re,shutil,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ph import S
import patch
R='/home/claude/kakebu';T='/home/claude/t32'
def make():
    s=S(subprocess.run(['git','-C',R,'show','HEAD:game/index.html'],capture_output=True,text=True,check=True).stdout);patch.run(s);return s
def syntax(t):
    open('/tmp/_g.js','w').write('\n;\n'.join(re.findall(r'<script>([\s\S]*?)</script>',t)));r=subprocess.run(['node','--check','/tmp/_g.js'],capture_output=True,text=True)
    if r.returncode:raise SystemExit(r.stderr[:600])
if __name__=='__main__':
    s=make();syntax(s.t);shutil.copytree(R+'/game/assets',T+'/assets',dirs_exist_ok=True);shutil.copy(R+'/game/sw.js',T)
    for f in os.listdir('newassets') if os.path.isdir('newassets') else []:shutil.copy('newassets/'+f,T+'/assets/'+f)
    # 소리: /mnt/project-files/snd/game → newsnd (보관) → assets/snd
    SRC='/mnt/project-files/snd/game'
    if os.path.isdir(SRC):
        os.makedirs('newsnd',exist_ok=True)
        for f in os.listdir(SRC):
            if f.endswith('.mp3'):shutil.copy(SRC+'/'+f,'newsnd/'+f)
    os.makedirs(T+'/assets/snd',exist_ok=True)
    for f in os.listdir('newsnd') if os.path.isdir('newsnd') else []:shutil.copy('newsnd/'+f,T+'/assets/snd/'+f)
    open(T+'/index.html','w').write(s.t);print('테스트판 완성, 문법 ok')
