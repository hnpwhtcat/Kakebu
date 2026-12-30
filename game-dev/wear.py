from parts import *
SW={'f':(cell(18),(127,197),(373,197),.80),'c':(cell(20),(124,197),(373,197),.78),'x':(cell(22),(127,199),(372,146),1.0)}
HD=[(222,188),(224,193),(246,210),(216,185),(233,225),(262,215)]
CL=[(218,68),(226,70),(256,70),(289,82),(237,70),(210,70)];CS=[(212,108),(226,108),(252,108),(283,112),(232,108),(208,108)]
CX_={'walk2':6,'dash1':18,'pose3':3}
def eyes(a,c):
    q=a.astype(np.float32);m=np.clip((q[...,0]-np.maximum(q[...,1],q[...,2])-30)/50,0,1);C=np.array(c,np.float32);v=q[...,0:1]/255;q[...,:3]=q[...,:3]*(1-m[...,None])+(C*v)*m[...,None];return q.astype(np.uint8)
HS=.108
def wear(n,path,ck=None,hd=0,pad=46):
    a=frame(n);H,W=a.shape[:2];B=blade(a);S=skull(a);o=Image.new('RGBA',(W+2*pad,H+2*pad))
    body=a.copy()
    if B:body[N.binary_dilation(B[0],iterations=1)&(body[...,0].astype(int)-np.maximum(body[...,1],body[...,2])>18)]=0;body[B[0]]=0;yy,xx=np.mgrid[0:H,0:W];d=(B[2]-B[1])/B[3];rx,ry=xx-B[1][0],yy-B[1][1];al_=rx*d[0]+ry*d[1];pe=np.abs(-rx*d[1]+ry*d[0]);body[(al_>0)&(al_<B[3]+5)&(pe<3.2)&(body[...,0]>150)&(al_>B[3]*.5)]=0
    if path=='c':body=eyes(body,(90,175,255))
    if S and path!='f':
        k=ck if ck is not None else 0;src,pv=(cell(6+k),CL[k]) if path=='c' else (cell(12+k),CS[k])
        f=.2 if path=='c' else .185;im1,R=scaled(src,f,0,(pv[0]*Q,pv[1]*Q));nx,ny=S[0]-(CX_.get(n,11))+pad,S[1]+(8 if S[3]>9 else 11)+pad;o.alpha_composite(im1,(max(0,round(nx-R)),max(0,round(ny-R))),(max(0,-round(nx-R)),max(0,-round(ny-R))))
    o.alpha_composite(Image.fromarray(body),(pad,pad))
    if B:
        src,g0,tip,wd=SW[path];h,tp=B[1],B[2];L=B[3]*1.08;ang=math.atan2(tp[1]-h[1],tp[0]-h[0])
        flip=math.cos(ang)<0
        src=src.copy();src[:,:int((g0[0]-(13 if path!='x' else 6))*Q)]=0;s0=src[::-1].copy() if flip else src;gy=392-g0[1] if flip else g0[1]
        im1,R=scaled(s0,L/(tip[0]-g0[0]),ang,(g0[0]*Q,gy*Q));x,y=h[0]+pad,h[1]+pad;p=(round(x-R),round(y-R));o.alpha_composite(im1,(max(0,p[0]),max(0,p[1])),(max(0,-p[0]),max(0,-p[1])))
    if S and path=='x':
        k=hd;im1,R=scaled(cell(k),HS,0,(HD[k][0]*Q,HD[k][1]*Q));x,y=S[0]+pad,S[1]+(1.5 if S[3]>9 else 4)+pad;p=(round(x-R),round(y-R));o.alpha_composite(im1,(max(0,p[0]),max(0,p[1])),(max(0,-p[0]),max(0,-p[1])))
    return o,(pad,pad,W,H)
if __name__=='__main__':
    P=[('idle0',0,1),('walk2',1,0),('dash1',3,5),('atk2',2,1),('atkh2',1,0),('cast4',1,1),('pose3',5,4)]
    S=3;W=112*S;H=122*S;O=Image.new('RGBA',(W*len(P),H*3),(84,92,68,255))
    for y,pt in enumerate('fcx'):
        for x,(n,ck,hd) in enumerate(P):
            q,(px,py,w,h)=wear(n,pt,ck,hd);bb=(px+w//2-56,py+h+6-122,px+w//2+56,py+h+6);q=q.crop(bb).resize((W,H),0);O.alpha_composite(q,(x*W,y*H))
    O.convert('RGB').save('/tmp/wear.png');print(O.size)
