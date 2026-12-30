import json,sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
from tz import fr
from dksheet import F
A1,_,_=fr('base','atk1');A1=np.array(A1)
def cut(poly):
    m=Image.new('L',(A1.shape[1],A1.shape[0]));ImageDraw.Draw(m).polygon(poly,fill=255);a=A1.copy();rgb=a[...,:3].astype(int)
    bone=(rgb[...,0]>95)&(rgb[...,0]-rgb[...,2]>18);a[(np.array(m)==0)|bone]=0;return a
# 오른쪽(앞다리)·왼쪽(뒷다리) 옆판, 기준점 = 허리 쪽 시작, 각도 = 허벅지 방향
PR=(cut([(47,56),(53,57),(58,61),(61,66),(57,68),(50,69),(47,66)]),(48.5,58.5),38)
PL=(cut([(33,56),(27,58),(21,62),(18,68),(22,71),(30,69),(34,66)]),(32.5,58.5),142)
def bone(a):
    r,g,b=[a[...,i].astype(int) for i in range(3)];return (a[...,3]>120)&(r>88)&(r-b>14)&(r-g<62)&(r-g>2)
def place(P,T,ang,s,shape,k=6):
    im,(ax,ay),a0=P;h,w=shape;I=Image.fromarray(im).resize((im.shape[1]*k,im.shape[0]*k),0);th=np.deg2rad(ang-a0);c,sn=np.cos(th),np.sin(th)
    # 출력(k배) → 입력
    M=(c/s,sn/s,(ax-(T[0]*c+T[1]*sn)/s)*k,-sn/s,c/s,(ay-(-T[0]*sn+T[1]*c)/s)*k)
    O=I.transform((w*k,h*k),Image.Transform.AFFINE,M,Image.Resampling.NEAREST);o=np.array(O).astype(np.float32);o[...,:3]*=o[...,3:]/255
    o=o.reshape(h,k,w,k,4).mean((1,3));al=o[...,3:];rgb=np.where(al>0,o[...,:3]*255/np.maximum(al,1),0);return rgb,al[...,0]>118
def apply(a,L,dark=1.):
    """L: [(판, 허벅지 시작점, 각도, 크기)]"""
    a=a.copy();h,w=a.shape[:2];pad=6;q=np.zeros((h+pad*2,w+pad*2,4),np.uint8);q[pad:pad+h,pad:pad+w]=a;B=bone(q);n0=q.copy()
    for P,T,ang,s in L:
        rgb,m=place(P,(T[0]+pad,T[1]+pad),ang,s,q.shape[:2]);ok=m&((n0[...,3]<90)|B)
        q[ok,:3]=np.clip(rgb[ok]*dark,0,255);q[ok,3]=255
    return q,pad
def legs(a):
    """뼈 허벅지 찾기"""
    h,w=a.shape[:2];B=bone(a);B[:int(h*.40)]=0;B[int(h*.80):]=0;lb,n=N.label(B,np.ones((3,3)));R=[]
    for i in range(1,n+1):
        ys,xs=np.nonzero(lb==i)
        if len(ys)<5:continue
        R.append((len(ys),(round(xs[ys<=ys.min()+1].mean(),1),int(ys.min())),(round(xs[ys>=ys.max()-1].mean(),1),int(ys.max()))))
    return sorted(R,reverse=True)
if __name__=='__main__':
    al=[x[0] for x in F['base']]
    for n in al:
        if n.rstrip('0123456789') in ('idle','walk','dash','cast','roar','hurt','guard','pose','win','revive','death','lnA','lnB','sp','fl','jp','th','watk'):
            a=np.array(fr('base',n)[0]);print(n,a.shape[1::-1],legs(a)[:5])
