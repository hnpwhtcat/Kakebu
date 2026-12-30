# 길별 데스나이트: 모든 칸에 칼·망토·후드 입히기 → dkw.webp
from parts import *
import sys,os
i=t.index('DK2M=');D2=json.loads(t[i+5:t.index(']]',i)+2]);K2=Image.open('/home/claude/kakebu/game/assets/dk2.webp').convert('RGBA')
SRCF={f[0]:(K1,f) for f in K};SRCF.update({f[0]:(K2,f) for f in D2})
def get(n):
    im_,f=SRCF[n];return np.array(im_.crop((f[1],f[2],f[1]+f[3],f[2]+f[4]))),f
# --- 칼 찾기: 가늘고 긴 붉은 덩어리
def blade2(a):
    q=a.astype(int);R_,G_,B_=q[...,0],q[...,1],q[...,2];A_=q[...,3]>100
    best=None
    for th in ((45,105),(70,150),(95,175)):
        m=A_&(R_-np.maximum(G_,B_)>th[0])&(R_>th[1]);m|=A_&(R_>190)&(R_-B_>28)&N.binary_dilation(m,iterations=2)
        L,k=N.label(m,np.ones((3,3)))
        for j in range(1,k+1):
            M=L==j;z=M.sum()
            if z<28:continue
            ys,xs=np.nonzero(M);P=np.stack([xs,ys],1).astype(float);c=P.mean(0);u,s,v=np.linalg.svd(P-c,full_matrices=False);d=v[0];T=(P-c)@d;w=np.abs((P-c)@np.array([-d[1],d[0]]));Ln=np.ptp(T);thick=z/max(Ln,1)
            if Ln<16 or thick>8 or w.max()>9:continue
            sc=Ln-3*max(0,thick-4.5)
            if best is None or sc>best[0]+1:
                lo,hi=T.min(),T.max();wl=w[T<lo+.22*Ln].mean();wh=w[T>hi-.22*Ln].mean();best=(sc,M,c,d,lo,hi,wl,wh,Ln)
    if not best:return None
    sc,M,c,d,lo,hi,wl,wh,Ln=best;p0,p1=c+d*lo,c+d*hi
    # 자루 쪽: 바깥으로 이어지는 불투명 점이 많은 쪽(손) + 두꺼운 쪽
    def near(p,sg):
        n=0
        for r_ in range(2,8):
            x,y=p+sg*d*r_
            for ox in(-1,0,1):
                xi,yi=int(round(x+ox)),int(round(y))
                if 0<=xi<a.shape[1] and 0<=yi<a.shape[0] and a[yi,xi,3]>100:n+=1
        return n
    s0=near(p0,-1)+6*(wl-wh);s1=near(p1,1)+6*(wh-wl)
    if s1>s0:p0,p1=p1,p0
    return M,p0,p1,Ln,abs(s0-s1)
if __name__=='__main__':
    names=[f[0] for f in K]+[f[0] for f in D2];names=[n for n in names if not n.startswith('spin')]
    S=2;cw,ch=112,104;cols=16;O=Image.new('RGB',(cols*cw*S//2*1,-(-len(names)//cols)*ch),(90,96,74))
    from PIL import ImageDraw
    O=Image.new('RGB',(cols*cw,-(-len(names)//cols)*ch),(90,96,74));dr=ImageDraw.Draw(O)
    for k,n in enumerate(names):
        a,f=get(n);im_=Image.fromarray(a);x,y=k%cols*cw,k//cols*ch;O.paste(im_,(x+4,y+12),im_);dr.text((x+2,y),n,fill=(255,255,255))
        B=blade2(a);S_=skull(a)
        if B:dr.line([(x+4+B[1][0],y+12+B[1][1]),(x+4+B[2][0],y+12+B[2][1])],fill=(0,255,0));dr.ellipse([x+4+B[1][0]-2,y+12+B[1][1]-2,x+4+B[1][0]+2,y+12+B[1][1]+2],fill=(255,255,0))
        if S_:dr.rectangle([x+4+S_[0]-5,y+12+S_[1]-6,x+4+S_[0]+5,y+12+S_[1]+6],outline=(0,200,255))
    O.save('/tmp/det.png');print(O.size,len(names))
