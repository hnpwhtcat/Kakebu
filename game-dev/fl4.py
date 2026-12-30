import fl1
from fl3 import *
import fl3
def sheet2(p):
    R=fl1.sheet(p,'c');return R
FS['x']=sheet2('bd151409-image.png')
for r in FS['x']:                      # 지배와 헷갈리지 않게 가장자리 보라를 조금 진하게
    for z in r:
        c=z[...,:3];l=c.min(2,keepdims=True)/255;w=np.clip((1-l)*2.6,0,1);z[...,:3]=np.clip(c*(1-w)+(c*np.array([.88,.62,1.04]))*w,0,255)
def sheetf():
    R=fl1.sheet('8220df73-image.png','c');
    for r in R:
        for z in r:
            c=(z[...,:3]-np.array([232,244,255.])*.18)/.82;z[...,:3]=np.clip(c*np.array([1.,.94,.72]),0,255)   # 노란 심을 조금 가라앉힌다
    return R
FS['f']=sheetf()
LC={'f':np.array([255,140,60.]),'c':np.array([150,205,255.]),'x':np.array([178,110,255.])}
def fl_img(p,r,i,h,fl,lean,root):
    z=FS[p][r][i%6];im,W_,H_=shrink(z,h=h,flip=fl);q=np.array(im).astype(np.float32)
    # 뿌리는 둥근 덩어리 대신 점점 옅게
    n=H_;f=np.ones(n);k=max(2,int(h*root))
    for j in range(k):f[n-1-j]=((j+.6)/k)**.8
    q[...,3]*=f[:,None]
    pad=int(abs(lean)*n)+2;o=np.zeros((n,W_+2*pad,4),np.float32)
    for y in range(n):
        up=(n-1-y)/n;s=int(round(lean*n*up**1.5));o[y,pad+s:pad+s+W_]=q[y]
    return o,W_/2+pad,n-1
def lay(A,q,x,y):
    x0,y0=int(round(x)),int(round(y));h,w=q.shape[:2];Y0,X0=max(0,y0),max(0,x0);Y1,X1=min(A.shape[0],y0+h),min(A.shape[1],x0+w);s=q[Y0-y0:Y1-y0,X0-x0:X1-x0];d=A[Y0:Y1,X0:X1];a=s[...,3:]/255;b=d[...,3:]/255;oa=a+b*(1-a);d[...,:3]=np.where(oa>0,(s[...,:3]*a+d[...,:3]*b*(1-a))/np.maximum(oa,1e-4),0);d[...,3:]=oa*255
def place(A,p,r,i,x,y,h,fl=False,lean=-.12,root=.28):
    if p=='f':h=h*.92
    q,cx,cy=fl_img(p,r,i,h,fl,lean,root);lay(A,q,x-cx,y-cy)
FA=.74
HILT={'f':(1.1,.95,.85),'c':(.86,.95,1.12),'x':(1.12,1.0,.86)}
BFH=.52
def fixb(n,a,B):
    H=a.shape[0]
    if n in('death5','revive0'):
        m=(a[...,3]>100)&(np.arange(H)[:,None]>H*.62)&(abs(a[...,0].astype(int)-a[...,2])<30)&(a[...,0]>95);L,k=N.label(m,np.ones((3,3)));z=N.sum(m,L,range(1,k+1));M=L==int(np.argmax(z))+1;ys,xs=np.nonzero(M);return M,np.array([xs.min(),ys[xs==xs.min()].mean()]),np.array([xs.max(),ys[xs==xs.max()].mean()]),np.ptp(xs),0
    if n[:3]=='sit' and B and B[1][1]>B[2][1]:return B[0],B[2],B[1],B[3],B[4]
    return B
FSC={'death0':.9,'death1':.7,'death2':.45,'death3':.3,'death4':0,'death5':0,'revive0':0,'revive1':.3,'revive2':.45,'revive3':.7,'revive4':.9}
def natural(n,p,t,eye,wf=True):
    a,ax,ay=D[n];H,W=a.shape[:2];pad=70;B=blade2(a);s=skull(a);B=fixb(n,a,B);body=a.copy();yy,xx=np.mgrid[0:H,0:W]
    if B:
        d=(B[2]-B[1])/max(B[3],1);rx,ry=xx-B[1][0],yy-B[1][1];al_=rx*d[0]+ry*d[1];pe=np.abs(-rx*d[1]+ry*d[0]);red=body[...,0].astype(int)-np.maximum(body[...,1],body[...,2])
        body[B[0]]=0;body[N.binary_dilation(B[0],iterations=1)&(red>18)]=0;body[(al_>0)&(al_<B[3]+5)&(pe<3.4)&((body[...,0]>150)&(al_>B[3]*.45)|(red>30))]=0
    if B and n[:3]!='sit':   # 붉은 손잡이를 새 칼 색으로
        q_=body[...,:3].astype(float);mr=(body[...,3]>0)&(al_<9)&(al_>-22)&(pe<11)&(q_[...,1]<=q_[...,2]+3)&(q_[...,0]-q_[...,1]>9)&(q_[...,0]<170)
        lm=q_.mean(2);body[mr,:3]=np.clip(lm[mr][:,None]*np.array(HILT[p])*1.15+6,0,255).astype('uint8')
    # 옛 칼이 가리던 다리를 위아래 갑옷 색으로 채운다
    hole=(a[...,3]>0)&(body[...,3]==0);sol=body[...,3]>0;src_=body.copy()
    for X in range(W):
        ys=np.nonzero(sol[:,X])[0]
        for Y in np.nonzero(hole[:,X])[0]:
            u=ys[ys<Y];v=ys[ys>Y]
            if len(u) and len(v) and v[0]-u[-1]<=19 and v[0]>H*.55:
                w=(Y-u[-1])/(v[0]-u[-1]);c=src_[u[-1],X,:3]*(1-w)+src_[v[0],X,:3]*w;c=c*.8 if c.max()<120 else np.array([38,36,42.]);body[Y,X]=(*c.astype('uint8'),255)
    if B is not None or n[:3]!='sit':pass
    e=wear.eyes(body,eye);m=(np.abs(xx-s[0]-.5)<5.5)&(np.abs(yy-s[1]-1)<6)&(body[...,3]>250)&(n[:4]!='roar' or ((np.abs(xx-s[0])<4.5)&(np.abs(yy-s[1])<4)));body=np.where(m[...,None],e,body)
    sh=(H+2*pad,W+2*pad,4);F=np.zeros(sh,np.float32);BO=np.zeros(sh,np.float32);BO[pad:pad+H,pad:pad+W]=body
    sx,sy=s[0]+pad,s[1]+pad;pr=n.rstrip('0123456789');ix=int(n[len(pr):]);fs=FSC.get(n,1.)
    K=[] if pr=='sit' or fs<.6 else [k for k in knees(a,n) if k[1]>s[1]+30 and k[1]>H*.45]
    el=EL.get(n,[(s[0]-22,s[1]+21) if pr=='walk' else (s[0]-28,s[1]+18.5)])
    r_=a.astype(int);bn=(r_[...,3]>200)&(r_[...,0]>120)&(r_[...,1]>85)&(r_[...,0]-r_[...,2]<90)&(r_[...,1]-r_[...,2]>8)
    el=[] if fs<.8 or pr=='sit' else [q for q in el if (bn&(np.hypot(xx-q[0],yy-q[1])<4.5)).sum()>=5]
    lean={'walk':-.32,'watk':-.34,'dash':-.7,'sp':-.22,'jp':-.2,'fl':-.08,'lnB':-.5}.get(pr,-.45 if n in('atk2','atk3','atkh4','atkh5') else -.14)
    fw=0 if pr!='jp' else (.25 if 3<=ix<=6 else -.2);lean=fw or lean
    front=(pr=='fl' and 3<=ix<=13) or (pr=='sp' and ix in(4,5,6,8))
    core=N.binary_erosion(np.pad(body[...,3]>200,pad),iterations=2)
    def pl(r,i,x,y,h,f=False,l=lean,rt=.28):
        if fs<=.1:return
        if rt<.3:      # 뿌리는 반드시 몸 안에
            g_=1 if x<sx else -1
            for _ in range(22):
                Y,X=int(y)-1,int(round(x))
                if core[Y-2:Y+2,X-1:X+2].sum()>=6:break
                x+=g_
        place(F,p,r,i,x,y,h*fs,f,l,rt)
    if fs<=.45:pl(1,t,sx-10,sy+4,20);pl(1,t+2,sx-18,sy+5,15,True)
    elif front:pl(0,t+3,sx-11,sy+12,22,True,-.18);pl(0,t,sx-3,sy+8,28,False,-.06);pl(0,t+2,sx+11,sy+12,21,False,.12);pl(1,t+5,sx+5,sy+8,17,True,.06)
    else:pl(0,t+3,sx-13,sy+9,20,True);pl(0,t,sx-7,sy+7,29);pl(1,t+2,sx-21,sy+11,17);pl(1,t+5,sx-4,sy+8,15,True)
    for i,(x,y) in enumerate(K):pl(1,t+i*3+1,x+pad,y+pad+4,17,bool(i),lean,.35);pl(1,t+i*3+4,x+pad+(3 if i else -3),y+pad+5,11,not i,lean,.35)
    for x,y in el:pl(1,t+3,x+pad-.5,y+pad+4,14,False,lean,.35)
    # 무기
    SWL=None;BF=Image.new('RGBA',(sh[1],sh[0]))
    if B:
        src,g0,tip,cut=SWD[p];s1=src.copy();s1[:,:int((g0[0]-cut)*Q)]=0;h,tp=B[1],B[2];L=max(B[3],26)*1.07;an=math.atan2(tp[1]-h[1],tp[0]-h[0]);fl=math.cos(an)<-.05
        if fl:s1=s1[::-1].copy()
        gy=392-g0[1] if fl else g0[1];im1,R=part((p,'s',fl),s1,L/(tip[0]-g0[0]),an,(g0[0]*Q,gy*Q));SW_=Image.new('RGBA',BF.size);paste(SW_,im1,R,h[0]+pad,h[1]+pad);SWL=np.array(SW_).astype(np.float32);bladef(BF,{'c':'c','x':'u','f':'v'}[p],t,(h[0]+pad,h[1]+pad),tp,L,an,BFH*(.9 if p=='f' else 1))
    BFa=np.array(BF).astype(np.float32)
    fa_=FA*(.87 if p=='f' else 1);F[...,3]*=fa_;BFa[...,3]*=fa_*min(1,fs*1.1)
    # 불빛이 비치는 정도
    fa=F[...,3]/255;ba=BFa[...,3]/255;g=lambda A,s_:N.gaussian_filter(A,s_)
    li=np.clip(g(fa,3.2)*1.5+g(ba,3)*.9,0,1)*(.9 if p=='f' else 1);sli=np.clip(g(ba,2.5)*1.5,0,1)
    def light(L_,li,k=1.):
        m=L_[...,3]>200;lum=L_[...,:3].max(2)/255;rim=m&~N.binary_erosion(m);amt=(li*(.22+.75*lum)*k+li*rim*.30)[...,None];L_[...,:3]=np.where(m[...,None],np.clip(L_[...,:3]*(1-.35*li[...,None])+LC[p]*amt,0,255),L_[...,:3]);return L_
    rb=(BO[...,0]-np.maximum(BO[...,1],BO[...,2])>28)&(BO[...,1]<70);rb[:pad+int(H*.55)]=False;BO[rb,:3]=np.array([30,28,32]) if n[0]=='w' else BO[rb,:3]
    if pr=='roar' and p!='f':
        au=(BO[...,3]>0)&(BO[...,3]<250)&(BO[...,0]>BO[...,1]*1.3)|(BO[...,3]>0)&(BO[...,0]>120)&(BO[...,0]>BO[...,1]*1.75);v=BO[...,0]/255;w_=np.clip(BO[...,1]/np.maximum(BO[...,0],1),0,1);BO[au,:3]=np.clip(v[au][:,None]*(LC[p]*(1-w_[au][:,None]*.6)+255*w_[au][:,None]*.6),0,255)
    lumB=BO[...,:3].max(2);solid=BO[...,3]>200
    ld=np.ones(sh[:2]);ld[pad:pad+H,pad:pad+W]-=.45*((np.abs(xx-s[0])<8)&(np.abs(yy-s[1])<9));BO=light(BO,li*ld,.72)
    # 갑옷의 새까만 틈으로만 불이 보인다 (밝은 철판과 뼈는 앞에 남음)
    skm=np.zeros(sh[:2],bool);skm[pad:pad+H,pad:pad+W]=(np.abs(xx-s[0])<8)&(np.abs(yy-s[1])<9)
    gap=np.clip((40-N.uniform_filter(lumB,(1,1)))/22,0,1)*solid*~skm;FR=F.copy();FR[...,3]*=gap*.6
    O=np.zeros(sh,np.float32);lay(O,F,0,0);lay(O,BO,0,0);lay(O,FR,0,0)
    if SWL is not None:
        lay(O,BFa,0,0);SWL=light(SWL,sli,.42);lay(O,SWL,0,0);b2=BFa.copy();ed=np.clip(1-N.distance_transform_edt(SWL[...,3]>0)/2.6,0,1);b2[...,3]*=ed*.25*(SWL[...,3]>0);lay(O,b2,0,0)
    O[...,3]=np.where(O[...,3]<26,0,O[...,3]);la,k_=N.label(O[...,3]>0,np.ones((3,3)));zz=np.bincount(la.ravel());mn=np.argmax(zz[1:])+1;ds=N.distance_transform_edt(la!=mn)
    for q in range(1,k_+1):
        if q!=mn and zz[q]<8 and ds[la==q].min()>6:O[la==q]=0
    return Image.fromarray(O.clip(0,255).astype('uint8')),ax+pad,ay+pad
# bladef는 'c'면 위로, 아니면 아래로 붙이므로 저주도 위로
_b=fl3.bladef
FS['u']=FS['x']
def bladef(o,p,*a):
    if p in 'uv':
        sv=FS['c'];FS['c']=FS['x' if p=='u' else 'f']
        try:_b(o,'c',*a)
        finally:FS['c']=sv
    else:_b(o,p,*a)
if __name__=='__main__':
    ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],18,index=1)
    I=['idle%d'%i for i in range(8)];Wk=['walk%d'%i for i in range(8)];A=['idle0','idle1']+['atk%d'%i for i in range(6)]
    EY_=dict(c=(215,242,255),x=(205,120,255));k=4;W,H=104,122;fr=[]
    for t in range(24):
        S_=Image.new('RGB',(W*k*3,H*k*2),(74,80,56));d=ImageDraw.Draw(S_)
        for r,(p,nm) in enumerate([('c','지배'),('x','저주')]):
            for c,(cn,L) in enumerate([('대기',I),('걷기',Wk),('기본 공격',A)]):
                o,ax,ay=natural(L[t%8],p,t,EY_[p]);C=Image.new('RGBA',(W,H));C.paste(o,(int(round(44-ax)),int(round(H-5-ay))));C=C.resize((W*k,H*k),0);S_.paste(C,(c*W*k,r*H*k),C);d.text((c*W*k+8,r*H*k+4),nm+' · '+cn,fill=(235,235,235),font=ft)
        fr.append(S_)
    P=[x.quantize(200,dither=0) for x in fr];P[0].save('dk-flame.gif',save_all=True,append_images=P[1:],duration=100,loop=0)
    fr[3].save('/tmp/fa.png');fr[12].save('/tmp/fb.png')

    k=7;Z=Image.new('RGB',(100*k*2,92*k),(74,80,56));d=ImageDraw.Draw(Z);f2=ImageFont.truetype(ft.path,26,index=1)
    for i,(p,nm) in enumerate([('c','지배'),('x','저주')]):
        o,ax,ay=natural('idle0',p,4,EY_[p]);C=Image.new('RGBA',(100,92));C.paste(o,(int(round(42-ax)),int(round(88-ay))));C=C.resize((100*k,92*k),0);Z.paste(C,(i*100*k,0),C);d.text((i*100*k+14,10),nm,fill=(235,235,235),font=f2)
    Z.save('/tmp/big.png')
