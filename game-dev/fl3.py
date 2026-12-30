from fl2 import *
import glob
LEGN={}
def knees(a,n):
    s=skull(a);L=[g for g in legs(a) if g[2][1]>s[1]+26 and g[2][1]-g[1][1]>5 and g[1][0]<s[0]+6]
    o=[]
    for g in L[:4]:
        if all(abs(g[2][0]-q[0])>8 for q in o):o.append(tuple(g[2]))
    return o[:2]
EL={'atk1':[(24,41)],'atk2':[(37,29)],'atk3':[(40,28)],'atk4':[(39,27)]}
def flame(o,p,r,i,x,y,h=None,ang=0,fl=False,al=1.):
    z=FS[p][r][i%6];im,W_,H_=shrink(z,h=h,flip=fl);
    if al<1:q=np.array(im).astype(float);q[...,3]*=al;im=Image.fromarray(q.astype('uint8'))
    if p=='c':ox,oy=W_/2,H_-1
    elif r==0:ox,oy=W_-1,1
    else:ox,oy=W_/2,1
    o.alpha_composite(im,(int(round(x-ox)),int(round(y-oy))))
def bladef(o,p,t,h,tp,L,an,sq=1.):
    z=FS[p][2][t%6];up=math.cos(an)>=0
    im,W_,H_=shrink(z,w=L*.86)
    q=np.array(im)
    if not up:q=q[:,::-1]
    A=q.astype(np.float32);A[...,3]*=.95;A[...,3]*=(1 if sq==1 else np.clip(.45+.55*(H_-np.arange(H_))/3.,0,1)[:,None]);c,s=math.cos(an),math.sin(an)
    # 칼날 방향으로 돌려 붙이기
    R=70;out=np.zeros((2*R,2*R,4),np.float32);yy,xx=np.mgrid[0:2*R*2,0:2*R*2];X=(xx+.5)/2-R;Y=(yy+.5)/2-R;u=c*X+s*Y;v=-s*X+c*Y
    if not up:v=-v
    sx=u-L*.12
    v=v/sq
    sy=(v+H_-.5) if p=='c' else (v-.5)
    P=A.copy();P[...,:3]*=P[...,3:]/255;ch=[N.map_coordinates(P[...,k],[sy,sx],order=1,cval=0).reshape(2*R,2,2*R,2).mean((1,3)) for k in range(4)];out=np.stack(ch,2);al=out[...,3:];out[...,:3]=np.where(al>1,out[...,:3]*255/np.maximum(al,1),0);out[...,3]=np.where(out[...,3]<30,0,out[...,3])
    o.alpha_composite(Image.fromarray(out.clip(0,255).astype('uint8')),(int(round(h[0]-R)),int(round(h[1]-R))))
def dressf(n,p,t,eye,sword=None):
    a,ax,ay=D[n];H,W=a.shape[:2];pad=70;B=blade2(a);s=skull(a);o=Image.new('RGBA',(W+2*pad,H+2*pad));body=a.copy();yy,xx=np.mgrid[0:H,0:W]
    if B:
        d=(B[2]-B[1])/max(B[3],1);rx,ry=xx-B[1][0],yy-B[1][1];al_=rx*d[0]+ry*d[1];pe=np.abs(-rx*d[1]+ry*d[0]);red=body[...,0].astype(int)-np.maximum(body[...,1],body[...,2])
        body[B[0]]=0;body[N.binary_dilation(B[0],iterations=1)&(red>18)]=0;body[(al_>0)&(al_<B[3]+5)&(pe<3.4)&((body[...,0]>150)&(al_>B[3]*.45)|(red>30))]=0
    e=wear.eyes(body,eye);m=(np.abs(xx-s[0]-.5)<5.5)&(np.abs(yy-s[1]-1)<6);body=np.where(m[...,None],e,body)
    sx,sy=s[0]+pad,s[1]+pad;K=knees(a,n);el=EL.get(n,[(s[0]-28,s[1]+18.5)])
    if n.startswith('walk'):el=[(s[0]-22,s[1]+21)]
    if p=='c':
        flame(o,p,0,t,sx-8,sy+3,25);flame(o,p,0,t+2,sx-18,sy+5,21);flame(o,p,1,t+4,sx-25,sy+9,13)
        for i,(x,y) in enumerate(K):flame(o,p,1,t+i*3+1,x+pad+(2 if x+pad>sx-12 else -2),y+pad+3,17)
        for x,y in el:flame(o,p,1,t+3,x+pad-2,y+pad+3,14)
    else:
        for i,(x,y) in enumerate(K):flame(o,p,1,t+i*3+1,x+pad,y+pad-3,13)
        flame(o,p,0,t,sx-3,sy+2,20)
    o.alpha_composite(Image.fromarray(body),(pad,pad))
    if p=='x':
        flame(o,p,0,t+1,sx-4.5,sy-3,19);flame(o,p,1,t+3,sx-22,sy+9,14)
        for x,y in el:flame(o,p,1,t+3,x+pad,y+pad-2,12)
    if B:
        src,g0,tip,cut=SWD[p];s1=src.copy();s1[:,:int((g0[0]-cut)*Q)]=0;h,tp=B[1],B[2];L=max(B[3],26)*1.07;an=math.atan2(tp[1]-h[1],tp[0]-h[0]);fl=math.cos(an)<-.05
        if fl:s1=s1[::-1].copy()
        gy=392-g0[1] if fl else g0[1];im1,R=part((p,'s',fl),s1,L/(tip[0]-g0[0]),an,(g0[0]*Q,gy*Q))
        if p=='c':
            off=3 if p=='c' else 0;bladef(o,p,t,(h[0]+pad,h[1]+pad),tp,L,an);paste(o,im1,R,h[0]+pad,h[1]+pad)
        else:paste(o,im1,R,h[0]+pad,h[1]+pad);bladef(o,p,t,(h[0]+pad,h[1]+pad),tp,L*.8,an)
    z=np.array(o);la,k=N.label(z[...,3]>0,np.ones((3,3)));zz=np.bincount(la.ravel());mn=np.argmax(zz[1:])+1;ds=N.distance_transform_edt(la!=mn)
    for q in range(1,k+1):
        if q!=mn and (zz[q]<6 and ds[la==q].min()>7):z[la==q]=0
    o=Image.fromarray(z)
    return o,ax+pad,ay+pad
if __name__=='__main__':
    ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],18,index=1)
    I=['idle%d'%i for i in range(8)];Wk=['walk%d'%i for i in range(8)];A=['idle0','idle1']+['atk%d'%i for i in range(6)]
    EY_=dict(c=(205,238,255),x=(200,95,255));k=4;W,H=104,122;fr=[]
    rows=[('c','지배'),('x','저주')];cols=[('대기',I),('걷기',Wk),('기본 공격',A)]
    for t in range(24):
        S_=Image.new('RGB',(W*k*3,H*k*2),(74,80,56));d=ImageDraw.Draw(S_)
        for r,(p,nm) in enumerate(rows):
            for c,(cn,L) in enumerate(cols):
                o,ax,ay=dressf(L[t%8],p,t,EY_[p]);C=Image.new('RGBA',(W,H));C.paste(o,(int(round(44-ax)),int(round(H-5-ay))));C=C.resize((W*k,H*k),0);S_.paste(C,(c*W*k,r*H*k),C);d.text((c*W*k+8,r*H*k+4),nm+' · '+cn,fill=(235,235,235),font=ft)
        fr.append(S_)
    P=[x.quantize(160,dither=0) for x in fr];P[0].save('dk-flame.gif',save_all=True,append_images=P[1:],duration=110,loop=0)
    fr[3].save('/tmp/fa.png');fr[5].save('/tmp/fb.png')
