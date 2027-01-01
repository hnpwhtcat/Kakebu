# 얼어붙은 창술사 새 그림 (HAN 07:11 "다시만들자", run3 07:27 "이대로넣자") -> newassets/ln37.webp + art37/ln37.json
# 지금보다 1.35배: 싸움 자세 높이 55 -> 약 74 (HD 픽셀). 그림은 줄이기만 한다 (원본 161px -> 74). 아틀라스는 1.4배로 저장하고 그릴 때 줄임 (다른 몹과 같은 방식)
import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'/mnt/project-files/art/duel/src')
D='/mnt/project-files/art/duel/'
t=open(D+'src/gf.py').read();exec(t[:t.index('def frames')])
K=.46;ST=1.4;RK=K*(.225/.57)
def cut(a,lab,n,b):
    c=a[b[0]:b[1]+1,b[2]:b[3]+1].copy();c[lab[b[0]:b[1]+1,b[2]:b[3]+1]!=n]=0;return Image.fromarray(c)
def grid(p):
    a,lab,o=load(p);rows=[[] for _ in range(5)]
    for n,b in o:rows[min(4,int(((b[0]+b[1])/2)/205))].append((b[2],n,b))
    return [[cut(a,lab,n,b) for x,n,b in sorted(r)[:6]] for r in rows]
def runrow():
    def one(p):
        a,l,o=load(p);o=sorted(o,key=lambda z:(z[1][0]>500,z[1][2]));return [cut(a,l,n,b) for n,b in o]
    R=one(D+'frozen_lancer_run2.png');R2=one(D+'frozen_lancer_run2_swap6.png')
    return [R[0],R[4],R2[5],R[3],R[1],R[2]]
A=grid(D+'frozen_lancer_1.png');B=grid(D+'frozen_lancer_2.png');RUN=runrow()
SEQ={'wait':[(A,0,i) for i in range(6)],'idle':[(A,1,i) for i in range(6)],'walk':[(A,2,i) for i in range(6)],'atk':[(A,3,i) for i in range(6)],
 'lose':[(A,4,i) for i in range(6)],'hit':[(A,4,0)],'throw':[(B,0,i) for i in range(6)],'pull':[(B,2,i) for i in range(6)],'back':[(B,3,i) for i in range(6)],
 # 필살: 3번째 칸(창 두 자루)은 빼고 2번째 칸을 한 번 더 · 6번째 칸(얼음 조각상)은 쓰러질 때만 쓰므로 끝은 서 있는 자세
 'rit':[(B,4,0),(B,4,1),(B,4,2),(B,4,2),(B,4,4),(A,0,0)]}
out={};tiles=[]
def add(img,k):
    f=down(img,k*ST);al=np.array(f)[...,3];h=al.shape[0];yy,xx=np.nonzero(al[int(h*.35):int(h*.75)]);ax=float(np.median(xx));return f,ax
for name,L in SEQ.items():
    out[name]=[]
    for (S,r,i) in L:tiles.append((name,add(S[r][i],K)))
for img in RUN:tiles.append(('run',add(img,RK)))
# 선반 쌓기
W=2048;x=y=sh=0;pos=[]
for name,(f,ax) in tiles:
    if x+f.width>W:x=0;y+=sh+2;sh=0
    pos.append((x,y));x+=f.width+2;sh=max(sh,f.height)
H=y+sh;atl=Image.new('RGBA',(W,H))
for (name,(f,ax)),(px,py) in zip(tiles,pos):
    atl.alpha_composite(f,(px,py));w,h=f.width/ST,f.height/ST
    out.setdefault(name,[]).append([px,py,round(w,1),round(h,1),round(ax/ST,1),round(h,1),24,f.width,f.height])
atl.save('/home/user/kakebu/game-dev/newassets/ln37.webp',quality=92,method=6)
json.dump(out,open('/home/user/kakebu/game-dev/art37/ln37.json','w'),separators=(',',':'))
print(W,H,{k:[(v[2],v[3]) for v in L][:3] for k,L in out.items()})
