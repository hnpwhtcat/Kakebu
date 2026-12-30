import numpy as np,sys,json
from PIL import Image,ImageDraw
from scipy import ndimage as N
from dksheet import F
from gp1 import poly,red,boneish
from gp2 import plate,PL
from tas import legs
DB={x[0]:x[1:] for x in F['base']};IM={}
def get(n):
    f=DB[n];s=f[6] if len(f)>6 and f[6] else 'k1'
    if s not in IM:IM[s]=np.array(Image.open('/home/claude/t32/assets/'+s+'.webp').convert('RGBA'))
    return IM[s][int(f[1]):int(f[1]+f[3]),int(f[0]):int(f[0]+f[2])].copy(),f
SPEC={}
def auto(n,rx,ang=0,L=21.5,dy=0,bot=30,w=11.5,extra=None,dx=0,view=1):
    """rx: 앞다리 뼈 시작 x (tasmap의 값)"""
    a,f=get(n);x,_,y=str(rx).partition('@');x=float(x);C=[c for c in legs(a) if abs(c[1][0]-x)<.8 and (not y or abs(c[1][1]-float(y))<=1.5)]
    if not C:print('!',n);return
    (x,y),(X,Y)=C[0][1:];sl=(X-x)/max(1,Y-y);yb=y;T=(x-5.2+dx,yb-4.2+dy);t=np.deg2rad(ang)
    x0,x1=x-w,x+.6;P=[(x0,yb+3),(x1,yb+3),(x1-np.tan(t)*bot,yb+bot),(x0-1-np.tan(t)*bot,yb+bot)];SPEC[n]=dict(T=T,ang=ang,L=L,P=[P]+(extra or []),view=view)
def do(n,s=None):
    s=s or SPEC[n];a,f=get(n);rd=red(a)&(a[...,3]>0);bn=boneish(a)&(a[...,3]>0);R=np.zeros(a.shape[:2],bool)
    for p in s['P']:R|=poly(a.shape[:2],p)
    b=a.copy();b[R&(a[...,3]>0)&~rd&~bn]=0;lb,k=N.label(b[...,3]>0,np.ones((3,3)));sz=np.bincount(lb.ravel())
    for i in range(1,k+1):
        if sz[i]<14 and (R&(lb==i)).any():b[lb==i]=0
    # 떨어진 작은 조각: 원래 그림에 따로 있던 게 아니면 지운다
    la,_=N.label(a[...,3]>0,np.ones((3,3)));za=np.bincount(la.ravel());near=N.binary_dilation(R,iterations=6)
    for i in range(1,k+1):
        m=lb==i
        if 0<sz[i]<18 and (m&near).any() and za[la[m]].max()>40:b[m]=0
    if s.get('off'):return b
    v=s.get('view',1);rgb,A=plate(a.shape[:2],PL[v],s['T'],s['ang'],s['L'],s.get('wx',1.08),v>0);ok=(A>128)&~rd&~(bn&(b[...,3]>0))
    for p in s.get('front',[]):ok&=~(poly(a.shape[:2],p)&(b[...,3]>0))
    b[ok,:3]=rgb[ok];b[ok,3]=255;return b
def grid(ns,out,k=4,cols=9,W=66,H=74):
    S=Image.new('RGB',(cols*W*k,((len(ns)+cols-1)//cols)*(H*k+14)),(150,158,142));d=ImageDraw.Draw(S)
    for i,n in enumerate(ns):
        a,f=get(n);o=do(n) if n in SPEC else a;c,b=int(f[4]),int(f[5]);C=Image.new('RGBA',(W,H));C.paste(Image.fromarray(o),(W//2-c,H-4-b));C=C.resize((W*k,H*k),0);x=i%cols*W*k;y=i//cols*(H*k+14);S.paste(C,(x,y+14),C);d.text((x+4,y+1),n+(' x%d y%d'%(c-W//2,b-H+4)),fill=(180,0,0))
        for q in range(0,W,10):d.line((x+((q-(c-W//2))%W)*0+q*k,y+14,x+q*k,y+17),fill=(200,60,60))
    S.save(out);print(S.size)
from tasmap import TB
ST=[n for n in TB if n.rstrip('0123456789') in ('idle','cast','guard','roar','pose','win','th') or n in ('death0','revive4','revive5','fl0','fl1','fl2','fl14','fl15','fl16','fl17','jp0','jp1','jp9','sp9')]
for n in ST:
    if TB[n][0]!='-':auto(n,TB[n][0])
if __name__=='__main__':grid(ST,'/tmp/ga.png')
