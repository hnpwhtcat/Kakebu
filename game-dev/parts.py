import re,json,math,numpy as np
from PIL import Image
from scipy import ndimage as N
SRC='/mnt/user-data/uploads/039390d6-image.jpg'
im=np.array(Image.open(SRC).convert('RGB')).astype(np.float32);Q=im.shape[1]/2352;C=392*Q
r,g,b=im[...,0],im[...,1],im[...,2];ex=g-np.maximum(r,b);al=np.clip(1-(ex-22)/110,0,1);rgb=np.stack([r,np.minimum(g,np.maximum(r,b)),b],-1)
def cell(i):
    y,x=int(i//6*C),int(i%6*C);return np.dstack([rgb[y:int(y+C),x:int(x+C)],al[y:int(y+C),x:int(x+C)]*255])
def scaled(a,f,rot=0,piv=None,out=None,flipy=False):
    """a: 원본칸, f: 배율, piv: 원본칸 기준점(px) → 결과와 기준점"""
    p=a.copy();p[...,:3]*=p[...,3:]/255
    H,W=p.shape[:2];f=f/Q if f<1 else f;c,s=math.cos(rot),math.sin(rot);px,py=piv
    R=int(math.hypot(W,H)*f)+4;D=np.zeros((2*R,2*R,4),np.float32);SS=3
    # 역변환 + 초과표본
    yy,xx=np.mgrid[0:2*R*SS,0:2*R*SS];X=((xx+.5)/SS-R)/f;Y=((yy+.5)/SS-R)/f
    sx=c*X+s*Y+px;sy=-s*X+c*Y+py
    pre=N.gaussian_filter(p,(.28/f,.28/f,0)) if f<.6 else p
    o=np.stack([N.map_coordinates(pre[...,k],[sy,sx],order=1,cval=0) for k in range(4)],-1).reshape(2*R,SS,2*R,SS,4).mean((1,3))
    A=o[...,3];col=np.where(A[...,None]>4,o[...,:3]*255/np.maximum(A[...,None],1),0).clip(0,255);m=A>120
    q=np.zeros((2*R,2*R,4),np.uint8);q[m,:3]=col[m];q[m,3]=255;return Image.fromarray(q),R
t=open('/home/claude/kakebu/game/index.html').read();i=t.index('K1M=');K=json.loads(t[i+4:t.index(']]',i)+2]);F={f[0]:f for f in K}
K1=Image.open('/home/claude/kakebu/game/assets/k1.webp').convert('RGBA')
def frame(n):
    f=F[n];return np.array(K1.crop((f[1],f[2],f[1]+f[3],f[2]+f[4])))
def blade(a):
    q=a.astype(int);m=(q[...,3]>100)&(q[...,0]-np.maximum(q[...,1],q[...,2])>45)&(q[...,0]>105);m|=(q[...,3]>100)&(q[...,0]>190)&(q[...,0]-q[...,2]>28)&N.binary_dilation(m,iterations=2)
    L,k=N.label(m,np.ones((3,3)));
    if not k:return None
    z=N.sum(m,L,range(1,k+1));j=int(np.argmax(z))+1
    if z[j-1]<25:return None
    M=L==j;ys,xs=np.nonzero(M);P=np.stack([xs,ys],1).astype(float);c=P.mean(0);u,s,v=np.linalg.svd(P-c,full_matrices=False);d=v[0];t_=(P-c)@d;w=np.abs((P-c)@np.array([-d[1],d[0]]))
    lo,hi=t_.min(),t_.max();L_=hi-lo;wl=w[t_<lo+.2*L_].mean();wh=w[t_>hi-.2*L_].mean()
    if wh>wl:d=-d;lo,hi=-hi,-lo
    return M,c+d*lo,c+d*hi,L_
def skull(a):
    q=a.astype(int);m=(q[...,3]>100)&(q[...,0]>150)&(q[...,1]>125)&(q[...,2]>95)&(q[...,0]-q[...,2]<75);m[int(a.shape[0]*.72):]=False
    M=N.binary_closing(np.pad(m,3),np.ones((3,3)),iterations=1)[3:-3,3:-3];L,k=N.label(M,np.ones((3,3)))
    if not k:return None
    z=N.sum(M,L,range(1,k+1));j=int(np.argmax(z))+1;ys,xs=np.nonzero(L==j);return (xs.min()+xs.max()+1)/2,(ys.min()+ys.max()+1)/2,xs.max()-xs.min()+1,ys.max()-ys.min()+1,z[j-1]
if __name__=='__main__':
    for n in ['idle0','walk2','dash1','atk2','atkh2','cast4','pose3','roar2','hurt1']:
        a=frame(n);B=blade(a);S=skull(a);print(n,a.shape[:2],S,B and (B[1].round(1),B[2].round(1),round(B[3],1)))
