import os
from gear import *
import wear
FM=json.load(open('dkfmap.json'));KS={'campdk':Image.open('/home/claude/kakebu/game/assets/campdk.webp').convert('RGBA'),'dk2':K2,'kl':Image.open('/home/claude/kakebu/game/assets/kl.webp').convert('RGBA')}
def getf(n):
    f=FM[n];im_=KS.get(f[6]) if len(f)>6 and f[6] else K1
    return np.array(im_.crop((int(f[0]),int(f[1]),int(f[0]+f[2]),int(f[1]+f[3])))),f
SW1=cell(18).copy();SV=os.environ.get('SV','B')
if SV!='A':
    # 폭을 줄이고, 가운데 불씨 문양이 작은 화면에서도 보이게 한다
    from scipy import ndimage as _N
    TH=float(os.environ.get('TH','.78'));C_=208;yy_,xx_=np.mgrid[0:SW1.shape[0],0:SW1.shape[1]]
    rgb=SW1[...,:3].astype(float);red=(rgb[...,0]-rgb[...,2]>70)&(xx_>140)&(SW1[...,3]>128)
    st=rgb*np.where(xx_>145,.80,1.)[...,None]
    core=np.abs(yy_-C_)<=np.interp(xx_,[146,195,275,345],[5.5,6.5,4.5,2.5]);core&=(xx_>=146)&(xx_<=345)
    for bx,l in ((192,24),(245,20),(296,14)):      # 가운데에서 비스듬히 갈라지는 룬 금
        t=(xx_-bx)/l;core|=(t>=0)&(t<=1)&(np.abs(np.abs(yy_-C_)-t*l*1.0-3)<4)
    d=_N.distance_transform_edt(~core);k=np.clip(1-(d-1)/6,0,1)*(xx_>145)*(~core)
    st=st*(1-k[...,None]*.7)+np.array([92,16,12.])*k[...,None]*.7

    dep=_N.distance_transform_edt(core)
    col=np.where((dep>=4)[...,None],np.array([255,196,96.]),np.array([240,92,34.]))
    st=np.where(core[...,None]&(SW1[...,3:4]>128),col,st)
    SW1=SW1.astype(float);SW1[...,:3]=st
    im_=Image.fromarray(SW1.clip(0,255).astype('uint8'));h_=int(round(im_.height*TH));im_=im_.resize((im_.width,h_),Image.BOX)
    o_=Image.new('RGBA',(im_.width,SW1.shape[0]));o_.paste(im_,(0,int(round(C_-C_*TH))));SW1=np.array(o_).astype(float)
SWD={'f':(SW1,(127,197),(373,197),13),'c':(cell(20),(124,197),(373,197),13),'x':(cell(22),(127,199),(372,146),6)}
HD=wear.HD;CL=wear.CL;CS=wear.CS
EY=[((213,175),(257,175)),((223,180),(266,183)),((239,194),(280,201)),((204,154),(250,150)),((230,207),(270,212)),((262,190),(307,200))]
def pick(n):
    m=re.match(r'([a-zA-Z]+)(\d+)$',n);a,i=m[1],int(m[2]);c=lambda L:L[min(i,len(L)-1)]
    ck={'idle':c([0,0,1,1,1,5,5,0]),'walk':c([1,2,2,4,1,2,2,4]),'dash':c([2,3,3,2]),'atk':c([1,1,2,3,2,1]),'watk':c([1,1,2,3,2,1]),'atkh':c([1,1,1,1,3,3,2,1]),'cast':c([1,1,2,2,2,1,1,1]),'roar':c([1,1,2,3,2,1]),'hurt':c([2,3,2,1]),'guard':1,'pose':c([1,5,5,0,0,0]),'death':0,'revive':0,'win':c([1,2,2,1,5,0]),'lnA':1,'lnB':3,'sp':c([1,2,3,3,2,2,3,3,2,1]),'fl':c([0,0,1,2,2,3,3,2,2,2,2,1,1,0,0,1,1,0]),'jp':c([0,1,2,3,3,3,2,3,3,1]),'th':c([1,1,2,2,3,1]),'spin':2,'sit':0}.get(a,1)
    hd={'walk':0,'dash':c([1,2,2,1]),'roar':c([1,3,3,3,1,1]),'hurt':c([3,3,1,1]),'pose':c([1,4,4,4,4,4]),'win':c([0,3,3,1,4,4]),'fl':c([1,4,4,0,0,3,3,3,3,3,0,0,0,0,1,1,1,1]),'th':c([1,1,3,3,1,1]),'jp':c([1,2,1,1,1,1,2,2,2,1])}.get(a,1)
    return a,i,ck,hd
def paste(o,im1,R,x,y):
    p=(round(x-R),round(y-R));o.alpha_composite(im1,(max(0,p[0]),max(0,p[1])),(max(0,-p[0]),max(0,-p[1])))
_c={}
def part(key,src,f,rot,pv):
    k=(key,round(f,3),round(rot,2))
    if k not in _c:_c[k]=scaled(src,f,rot,pv)
    return _c[k]
def dress(n,path):
    a,f=getf(n);H,W=a.shape[:2];pad=60;pr,i,ck,hd=pick(n);B=blade2(a);S=skull(a)
    if n in('death5','revive0'):
        B=None;m=(a[...,3]>100)&(np.arange(H)[:,None]>H*.62)&(abs(a[...,0].astype(int)-a[...,2])<30)&(a[...,0]>95);L,k=N.label(m,np.ones((3,3)))
        if k:
            z=N.sum(m,L,range(1,k+1));M=L==int(np.argmax(z))+1;ys,xs=np.nonzero(M);B=(M,np.array([xs.min(),ys[xs==xs.min()].mean()]),np.array([xs.max(),ys[xs==xs.max()].mean()]),np.ptp(xs),0)
    o=Image.new('RGBA',(W+2*pad,H+2*pad));body=a.copy();yy,xx=np.mgrid[0:H,0:W]
    if B:
        d=(B[2]-B[1])/max(B[3],1);rx,ry=xx-B[1][0],yy-B[1][1];al_=rx*d[0]+ry*d[1];pe=np.abs(-rx*d[1]+ry*d[0]);red=body[...,0].astype(int)-np.maximum(body[...,1],body[...,2])
        body[B[0]]=0;body[N.binary_dilation(B[0],iterations=1)&(red>18)]=0;body[(al_>0)&(al_<B[3]+5)&(pe<3.4)&((body[...,0]>150)&(al_>B[3]*.45)|(red>30))]=0
    q=body.astype(np.float32);ok=q[...,3]>100;cx,cy=xx[ok].mean(),yy[ok].mean()
    lie=False
    if S:
        d=np.array([cx-S[0],cy-S[1]]);d/=np.hypot(*d);ang=math.atan2(d[1],d[0])-math.pi/2;lie=abs(ang)>1.05
        sk=(np.abs(xx-S[0])<9)&(np.abs(yy-S[1])<9);ew=5.5 if pr!='roar' else 4;sk2=(np.abs(xx-S[0]-.5)<ew)&(np.abs(yy-S[1]-1)<(6 if pr!='roar' else 3.2))
        if path=='c':
            e=wear.eyes(body,(90,175,255));body=np.where(sk2[...,None],e,body)
        if path=='x':
            r_,g_,b_=[body[...,k].astype(int) for k in range(3)];bone=(r_>95)&(g_>75)&(r_-b_<95)&((np.abs(xx-S[0])<7)&(np.abs(yy-S[1])<8.5));body[bone|(sk&(r_-np.maximum(g_,b_)>25)&(np.abs(xx-S[0])<7))]=0
        if path!='f':
            base=6 if path=='c' else 12;src=cell(base+ck);pv=(CL if path=='c' else CS)[ck];sc=.186 if path=='c' else .18
            rot=ang if lie else max(-.25,min(.3,ang*.3))
            nx,ny=(S[0]+11*d[0],S[1]+11*d[1]) if lie else (S[0]+16*d[0]-3,S[1]+1+max(5,9*d[1]))
            im1,R=part((path,ck),src,sc,rot,(pv[0]*Q,pv[1]*Q))
            lay=Image.new('RGBA',o.size);paste(lay,im1,R,nx+pad,ny+pad)
            if pr not in('jp','fl') or 0:
                z=np.array(lay);z[int(pad+max(f[5],H-1)+1):]=0;lay=Image.fromarray(z)
            o.alpha_composite(lay)
    o.alpha_composite(Image.fromarray(body),(pad,pad))
    if B:
        src,g0,tip,cut=SWD[path];s1=src.copy();s1[:,:int((g0[0]-cut)*Q)]=0;h,tp=B[1],B[2];L=max(B[3],26)*1.07;an=math.atan2(tp[1]-h[1],tp[0]-h[0]);fl=math.cos(an)<-.05
        if fl:s1=s1[::-1].copy()
        gy=392-g0[1] if fl else g0[1];im1,R=part((path,'s',fl),s1,L/(tip[0]-g0[0]),an,(g0[0]*Q,gy*Q));paste(o,im1,R,h[0]+pad,h[1]+pad)
    if S and path=='x':
        rot=ang*.9 if lie else 0;k=1 if lie else hd;f_=.082;im1,R=part(('h',k),cell(k),f_,rot,(HD[k][0]*Q,HD[k][1]*Q));hx,hy=S[0]+pad,S[1]+1.5+pad
        if S[3]<=9:hy+=2.5
        paste(o,im1,R,hx,hy);px=o.load()
        for (ex,ey) in EY[k]:
            vx,vy=(ex-HD[k][0])*f_,(ey-HD[k][1])*f_;x=round(hx)+vx*math.cos(rot)-vy*math.sin(rot);y=round(hy)+vx*math.sin(rot)+vy*math.cos(rot);X,Y=int(math.floor(x)),int(math.floor(y))
            if 0<=X<o.width-1 and px[X,Y][3]>0:px[X,Y]=(226,160,255,255);px[X,Y+1]=(140,60,215,255) if px[X,Y+1][3]>0 else px[X,Y+1]
    z=np.array(o);ys,xs=np.nonzero(z[...,3]);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    return z[y0:y1,x0:x1],f[4]+pad-x0,f[5]+pad-y0
if __name__=='__main__':
    NM=[n for n in FM if not(n.startswith('spin'))];out={};ims=[]
    seen={}
    for p in 'fcx':
        for n in NM:
            key=(p,)+tuple(FM[n][:6]);z,ax,ay=dress(n,p);ims.append((p,n,z,ax,ay))
    for P_ in 'fcx':
        I=[k for k in range(len(ims)) if ims[k][0]==P_];WW=2000;x=y=h=0;pos={}
        for k in sorted(I,key=lambda k:-ims[k][2].shape[0]):
            H_,W_=ims[k][2].shape[:2]
            if x+W_>WW:x=0;y+=h+1;h=0
            pos[k]=(x,y);x+=W_+1;h=max(h,H_)
        Z=Image.new('RGBA',(WW,y+h))
        for k in I:
            p,n,z,ax,ay=ims[k];X,Y=pos[k];Z.paste(Image.fromarray(z),(X,Y));out.setdefault(p,{})[n]=[X,Y,z.shape[1],z.shape[0],round(float(ax),1),round(float(ay),1)]
        OD=f'/home/claude/t30/assets/dkw{P_}.webp';Z.save(OD,lossless=True,quality=100,method=6);print(Z.size,os.path.getsize(OD),len(I))
    json.dump(out,open('dkw.json','w'),separators=(',',':'))
    from PIL import ImageDraw
    for p in 'cx':
        cw,ch,cols=112,112,16;L=[q for q in ims if q[0]==p];O=Image.new('RGB',(cols*cw,-(-len(L)//cols)*ch),(90,96,74));dr=ImageDraw.Draw(O)
        for k,(_,n,z,ax,ay) in enumerate(L):
            x,y=k%cols*cw,k//cols*ch;im_=Image.fromarray(z);O.paste(im_,(int(x+50-ax),int(y+100-ay)),im_);dr.text((x+2,y),n,fill=(255,255,255))
        O.save(f'/tmp/all_{p}.png')

    def rec(a,c):
        q=a.astype(np.float32);r_,g_,b_=q[...,0],q[...,1],q[...,2];mx=np.maximum(np.maximum(r_,g_),b_);mn=np.minimum(np.minimum(r_,g_),b_);v=mx[...,None]/255;w=(mn/np.maximum(mx,1))[...,None];C=np.array(c,np.float32);q[...,:3]=np.clip(v*(C*(1-w)+255*w),0,255);return q.astype(np.uint8)
    for nm in('dktr','slfx'):
        A_=np.array(Image.open(f'/home/claude/kakebu/game/assets/{nm}.webp').convert('RGBA'))
        for sfx,c in(('c',(80,165,255)),('x',(170,80,255))):
            Image.fromarray(rec(A_,c)).save(f'/home/claude/t30/assets/{nm}{sfx}.webp',lossless=True,quality=100,method=6);print(nm+sfx,os.path.getsize(f'/home/claude/t30/assets/{nm}{sfx}.webp'))
