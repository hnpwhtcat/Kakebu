import pickle,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
from gp1 import SP,EX,poly,red,boneish,fr
im=np.array(Image.open('dknew2/plate.jpg').convert('RGB')).astype(int);bg=(im.min(2)>205);lb,k=N.label(bg);ed=set(lb[0])|set(lb[-1])|set(lb[:,0])|set(lb[:,-1]);out=np.isin(lb,[e for e in ed if e]);out=N.binary_dilation(out,iterations=3)
fg=N.binary_opening(~out,iterations=3);lb,k=N.label(fg);ob=N.find_objects(lb);sz=np.bincount(lb.ravel())[1:];I=sorted(np.argsort(-sz)[:3],key=lambda i:ob[i][1].start);PL=[]
for i in I:
    o=ob[i];a=np.zeros((o[0].stop-o[0].start,o[1].stop-o[1].start,4),np.uint8);a[...,:3]=im[o];a[...,3]=(lb[o]==i+1)*255;PL.append(a)
print([p.shape for p in PL])
def tone(rgb):  # 갑옷 톤: 살짝 어둡고 대비를 키움
    l=rgb.mean(-1,keepdims=True);x=(rgb-l)*.35+l;return ((x-60)*1.3+45)*np.array([.97,.98,1.06])
def plate(shape,P,T,ang,L,wx=1.,flip=False,K=5):
    """T = 판 위쪽 가운데, L = 게임 크기 길이"""
    p=P[:,::-1] if flip else P;h,w=shape;s=p.shape[0]/L;t=np.deg2rad(ang);c,sn=np.cos(t),np.sin(t);cx=p.shape[1]/2;f=p.astype(np.float32);f[...,:3]*=f[...,3:]/255
    yy,xx=np.mgrid[:h*K,:w*K]/K+.5/K;dx,dy=xx-T[0],yy-T[1];u=(dx*c+dy*sn)*s/wx+cx;v=(-dx*sn+dy*c)*s
    big=np.stack([N.map_coordinates(N.uniform_filter(f[...,i],int(s/2)),[v,u],order=1,cval=0) for i in range(4)],-1);o=big.reshape(h,K,w,K,4).mean((1,3));A=o[...,3];rgb=np.where(A[...,None]>4,o[...,:3]*255/np.maximum(A[...,None],1),0);return tone(rgb).clip(8,255),A
def clean(n):
    a=fr[n].copy();p,*_=SP[n];rd=red(a);bn=boneish(a);R=poly(a.shape[:2],p)
    if n in EX:R|=poly(a.shape[:2],EX[n])
    b=a.copy();b[R&(a[...,3]>0)&~rd&~bn]=0;lb,k=N.label(b[...,3]>0,np.ones((3,3)));sz=np.bincount(lb.ravel())
    for i in range(1,k+1):
        if sz[i]<14:b[lb==i]=0
    return a,b,rd,bn
# 허리띠 바로 아래 가운데(판 위쪽), 각도, 길이
TP={'idle0':((33,33),0,21.5),'idle4':((33.6,34),0,22.5),'cast3':((40.2,34.5),-4,21.5),'A1':((36,65),0,21),'A3':((34.6,30.5),2,20.5),'A4':((36.6,30.5),9,20.5)}
def do(n,view=0,flip=False,wx=1.,low=0):
    a,b,rd,bn=clean(n);T,ang,L=TP[n]
    if low:T=(T[0],T[1]+low);L-=low*.8
    rgb,A=plate(a.shape[:2],PL[view],T,ang,L,wx,flip);ok=(A>128)&~(rd&(a[...,3]>0))&~(bn&(b[...,3]>0))
    if n in('A3','A4'):   # 앞을 지나는 팔은 남긴다
        x=np.arange(a.shape[1])[None,:];ok&=~((b[...,3]>0)&(x>T[0]+4.5))
    b[ok,:3]=rgb[ok];b[ok,3]=255;return b
if __name__=='__main__':
    k=6;rows=[('지금 (천)',lambda n:fr[n]),('추천: 정면 판',lambda n:do(n,0,wx=1.12)),('비스듬한 판',lambda n:do(n,1,True,wx=1.08))]
    S=Image.new('RGB',(6*430,len(rows)*470),(150,158,142));d=ImageDraw.Draw(S);import glob;ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],22,index=1)
    for r,(nm,fn) in enumerate(rows):
        for i,n in enumerate(SP):
            I=Image.fromarray(fn(n));x0=max(0,I.width//2-36);I=I.crop((x0,max(0,I.height-76),x0+72,I.height)).resize((72*k,min(76,I.height)*k),0);S.paste(I,(i*430,r*470+468-I.height),I)
        d.text((8,r*470+6),nm,fill=(150,20,20),font=ft)
    S.save('groin-plate-test.png')
