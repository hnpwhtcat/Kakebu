import numpy as np
from PIL import Image,ImageDraw,ImageEnhance
from scipy import ndimage as N
from refatk import c as cur
def cells(fn,n):
    a=np.array(Image.open(fn).convert('RGBA'));m=a[...,3]>60;lb,k=N.label(N.binary_dilation(m,iterations=3));ob=N.find_objects(lb);sz=np.bincount(lb.ravel())[1:];I=sorted(np.argsort(-sz)[:n],key=lambda i:ob[i][1].start);R=[]
    for i in I:
        o=ob[i];q=a[o].copy();q[lb[o]!=i+1]=0;R.append((q,o[1].start,o[0].start))
    return a,R
def small(q,s,wx=1.):
    f=q.astype(np.float32);f[...,:3]*=f[...,3:]/255;h,w=q.shape[:2];nw,nh=round(w/s*wx),round(h/s)
    g=np.stack([np.array(Image.fromarray(f[...,i]).resize((nw,nh),Image.LANCZOS)) for i in range(4)],-1);A=g[...,3].clip(0,255);rgb=np.where(A[...,None]>8,g[...,:3]*255/np.maximum(A[...,None],1),0).clip(0,255)
    o=np.zeros((nh,nw,4),np.uint8);k=A>112;o[k,:3]=rgb[k];o[k,3]=255;return o
if __name__=='__main__':
    a,R=cells('dknew2/atk.png',6);print(a.shape,'투명',(a[...,3]==0).mean().round(2),[r[0].shape[:2] for r in R])
    def body(q):m=q[...,3]>120;ys=np.nonzero(m.any(1))[0];return ys.min(),ys.max()
    s=R[0][0].shape[0]/73;print('scale',round(s,2));foot=max(r[2]+body(r[0])[1] for r in R)
    out=[]
    for q,x,y in R:
        # 뒷발 왼끝 기준 맞춤
        m=q[...,3]>120;h=q.shape[0];b=m[int(h*.93):];xs=np.nonzero(b.any(0))[0];lx=xs.min();out.append((small(q,s),lx/s,(foot-y)/s))
    k=4;W,H=130,130;fr=[]
    im,f=cur('idle0');id0=np.array(im);fx=np.nonzero(id0[int(id0.shape[0]*.93):,:,3].any(0))[0].min()
    def put(S,o,lx,ly,cx):I=Image.fromarray(o).resize((o.shape[1]*k,o.shape[0]*k),0);S.paste(I,(int((cx+30-lx)*k),int((H-6-ly)*k)),I)
    old=[cur('atk%d'%i) for i in range(6)]
    seq=[None]*4+[0,1,1,2,3,3,4,5]
    for t in seq:
        S=Image.new('RGB',(W*2*k,H*k),(136,146,130))
        for side in (0,1):
            if t is None:put(S,id0,fx,f[5]-1,side*W)
            elif side:put(S,*out[t],W)
            else:
                I,g=old[t];put(S,np.array(I),g[4]-(f[4]-fx),g[5]-1,0)
        fr.append(S)
    P=[x.quantize(120,dither=0) for x in fr];P[0].save('dk-newattack.gif',save_all=True,append_images=P[1:],duration=[130]*4+[90]*8,loop=0)
    T=Image.new('RGB',(W*3*7,H*3),(136,146,130));k=3;put(T,id0,fx,f[5]-1,0)
    for i,o in enumerate(out):put(T,*o,(i+1)*W)
    T.save('/tmp/na.png')
    l=lambda o:(o[...,3]>200)&(o[...,:3].mean(2)<110)&(np.ptp(o[...,:3].astype(int),2)<40)
    for n,o in (('idle',id0),('new',out[0][0])):print(n,l(o).sum(),o[...,:3][l(o)].mean(0).round(1))
