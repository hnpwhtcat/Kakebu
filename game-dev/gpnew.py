from gpman import *
import gpall
from newgif import load,cur
f0=DB['idle0'];i0=np.array(cur('idle0')[0]);fx=np.nonzero(i0[int(i0.shape[0]*.93):,:,3].any(0))[0].min()
def hx(o):
    m=o[...,3]>120;f=np.nonzero(m.any(1))[0].max();r=o[...,:3].astype(int);dk=m&(r.mean(2)<110);return np.median(np.nonzero(dk[f-50:f-38])[1])
def swtone(o):  # 칼 색: 대기 칼처럼 밝은 심
    a=o.copy();r=a[...,:3].astype(float);m=(a[...,3]>0)&(r[...,0]>150)&(r[...,1]<110)&(r[...,0]>r[...,1]*1.7);t=np.clip((r[...,0]-150)/90,0,1)[...,None];tg=np.array([252,92,80.]);a[...,:3]=np.where(m[...,None],r*(1-.55*t)+tg*.55*t,r).clip(0,255);return a
NEW={}
for i,(o,lx,ly) in enumerate(load('dknew2/atk.png',6)):NEW['atk%d'%i]=(o,lx+f0[4]-fx,ly+1)
for i,(o,lx,ly) in enumerate(load('dknew2/atkh.png',8,3.16,1.04)):NEW['atkh%d'%i]=(swtone(o),lx+f0[4]-fx,ly+1)
w0=np.array(cur('walk0')[0]);dw=DB['walk0'][4]-hx(w0)
for i,(o,lx,ly) in enumerate(load('dknew2/watk.png',6,3.62,1.1)):
    m=o[...,3]>120;NEW['watk%d'%i]=(swtone(o),hx(o)+dw,np.nonzero(m.any(1))[0].max()+1)
_g=gpall.get
def get2(n):
    if n in NEW:o,x,y=NEW[n];return o.copy(),[0,0,o.shape[1],o.shape[0],x,y]
    return _g(n)
gpall.get=get2
import gpman;gpman.get=get2;get=get2
# ---- 고침
for i,(x,y,a) in enumerate(W):SPEC['walk%d'%i]['P']=[B(x-5,x+5,y+9,y+17)]
def fl(n,cx,foot,T=None):
    yk=foot-27;s=SPEC[n];yt=s['T'][1]+8;s['P']=[[(cx-5.6,yt),(cx+5.2,yt),(cx+4,yk),(cx+1.2,yk+7),(cx-.5,yk+11),(cx-5.6,yk+11)]]
for n in ('fl2','fl3','fl4','fl5','fl6','fl10','fl11','fl12','fl13','fl14'):
    a,f=get(n);fl(n,SPEC[n]['T'][0],f[5])
SPEC['jp2']['P'][0]=[(28,44),(38,38),(41,38),(41,46),(38,51),(30,57),(27,52)]
sh=lambda P,dx,dy:[(x+dx,y+dy) for x,y in P]
J=[[(36.5,56),(48,52),(48,59),(42.5,64.5),(40,69),(38.5,75),(29.5,75),(31,67),(36,66)],[(17,57),(31.5,53),(31.5,64),(17,67)]]
S('jp4',(43,42.5),14,20,J);S('jp5',(50.3,43.5),14,20,[sh(p,7.3,-.5) for p in J]);S('jp6',(31,52.3),14,20,[sh(p,-12.6,9) for p in J])
S('jp7',(20,30),0,20,[[(7,44),(12,41),(19,49),(19,58),(7,58)]],off=1)
S('jp8',(26.5,35),0,19.5,[[(20.5,47),(33,46),(34,60),(20,60)]],front=ar(8,50,28,44.8))
x,y=SPEC['th4']['T'];SPEC['th4']['P'].append([(x-16,y+13),(x-7,y+8),(x-7,y+34),(x-19,y+34),(x-19,y+22)])
if __name__=='__main__':
    for n in NEW:print(n,get(n)[0].shape[:2],[(c[0],tuple(float(v) for v in c[1]),tuple(float(v) for v in c[2])) for c in legs(get(n)[0])[:5]])
    grid(['fl2','fl3','fl4','fl5','fl6','fl10','fl11','fl13','fl14','jp2','jp4','jp5','jp6','jp7','jp8','th4','walk1','walk6'],'/tmp/gm2.png',k=4,cols=9,H=80)
    from gpv import view
    view(list(NEW),'/tmp/v5.png',H=52,cols=7,fnc=get2)
