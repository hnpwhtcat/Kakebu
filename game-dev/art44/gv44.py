# v12.44~46 그림: 묘지 네 마리(망자의 왕·묘지기·살덩이 골렘·구울) + 마무리 일격 + 붉은 베기 -> newassets/gv44.webp, art44/gv44.json
import json,numpy as np
from PIL import Image
from scipy import ndimage
A='/mnt/project-files/art/';ST=1.4
def load(p):
    a=np.array(Image.open(p).convert('RGBA'));a[a[...,3]<90]=0;return a
def cells(p,R,C):
    a=load(p);H,W=a.shape[:2];ch,cw=H/R,W/C
    lab,n=ndimage.label(a[...,3]>0);sl=ndimage.find_objects(lab);area=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
    box=[(s[0].start,s[0].stop,s[1].start,s[1].stop) for s in sl]
    core={};used=set()
    for r in range(R):
        for c in range(C):
            y0,y1,x0,x1=int(r*ch),int((r+1)*ch),int(c*cw),int((c+1)*cw)
            L=lab[y0:y1,x0:x1];ids,cnt=np.unique(L[L>0],return_counts=True)
            best=None
            for i,k in sorted(zip(ids,cnt),key=lambda z:-z[1]):
                if i in used:continue
                b=box[i-1];by=b[1]-1;bx=(b[2]+b[3])/2
                if y0<=by<y1+ch*.15 and x0<=bx<x1:best=i;break
            if best is None:
                for i,k in sorted(zip(ids,cnt),key=lambda z:-z[1]):
                    if i not in used:best=i;break
            if best:used.add(best);core[(r,c)]=[best]
    cid={v[0]:k for k,v in core.items()}
    for i in range(1,n+1):
        if i in cid or area[i-1]<12:continue
        b=box[i-1];bd=1e9;bk=None
        for j,k in cid.items():
            q=box[j-1];dx=max(0,q[2]-b[3],b[2]-q[3]);dy=max(0,q[0]-b[1],b[0]-q[1]);d=dx*dx+dy*dy
            if d<bd:bd=d;bk=k
        if bk and bd<60*60:core[bk].append(i)
    out={}
    for (r,c),ids in core.items():
        m=np.isin(lab,ids);ys,xs=np.nonzero(m);b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1)
        im=a[b[0]:b[1],b[2]:b[3]].copy();im[~m[b[0]:b[1],b[2]:b[3]]]=0
        out[(r,c)]=(im,b,(c*cw,r*ch),ids[0],box[ids[0]-1])
    return out,ch,cw
def down(im,k):
    i=Image.fromarray(im).convert('RGBa');i=i.resize((max(1,round(i.width*k)),max(1,round(i.height*k))),Image.LANCZOS).convert('RGBA')
    a=np.array(i);a[a[...,3]<28]=0;return Image.fromarray(a)
tiles=[];J={}
def enemy(name,p,R,C,hd,meas=None):
    F,ch,cw=cells(p,R,C);im0,b0,o0,_,cb=F[(0,0)]
    top=meas if meas is not None else cb[0]
    K=hd/(cb[1]-top);k=K*ST;fr={}
    for r in range(R):
        _,br,orr,_,cbr=F[(r,0)];core=cbr;fy=core[1]-orr[1]
        sub=F[(r,0)][0];al=sub[...,3]>0;h=al.shape[0];yy,xx=np.nonzero(al[int(h*.35):int(h*.75)])
        fx=np.median(xx)+br[2]-orr[0]
        for c in range(C):
            if (r,c) not in F:continue
            im,b,o,_,_=F[(r,c)];ax=o[0]+fx-b[2];ay=o[1]+fy-b[0]
            t=down(im,k);fr[(r,c)]=len(tiles);tiles.append([t,ax*k,ay*k,name,(r,c)])
    J[name]=fr;print(name,'K',round(K,3),'idle px',cb[1]-top)
enemy('fking',A+'fking3.png',6,6,120)
enemy('gkeeper',A+'gkeeper2.png',5,6,100,meas=75)
enemy('fgolem',A+'fgolem2.png',5,6,70)
enemy('ghoul',A+'ghoul2.png',5,6,50)
# 마무리 일격 (게임 크기 그대로, 발 기준)
FIN=[1,2,3,4,6,7,8,9,10,11,12];J['fin']=[]
for n in FIN:
    s=Image.open('/mnt/project-files/v1246/finisher/%d.png'%n).convert('RGBA');a=np.array(s);ys,xs=np.nonzero(a[...,3]>150);f=ys.max();fx=xs[ys>f-4];cx=(fx.min()+fx.max())/2
    bb=s.getbbox();c=s.crop(bb);J['fin'].append(len(tiles));tiles.append([c,cx-bb[0],f+1-bb[1],'fin',n])
# 붉은 베기 / 보라 폭발: skill_scythe2.png 3줄
a=load(A+'skill_scythe2.png');J['sl']=[]
for c in range(4):
    sub=a[682:940,c*384:(c+1)*384].copy();lab,n=ndimage.label(sub[...,3]>0)
    keep=np.zeros_like(lab,bool)
    for i,s in enumerate(ndimage.find_objects(lab)):
        if s[0].stop<250:keep|=lab==i+1
    sub[~keep]=0;ys,xs=np.nonzero(sub[...,3]);b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1);im=sub[b[0]:b[1],b[2]:b[3]]
    t=down(im,.42);J['sl'].append(len(tiles));tiles.append([t,t.width/2,t.height/2,'sl',c])
W=2048;x=y=sh=0;pos=[]
order=sorted(range(len(tiles)),key=lambda i:-tiles[i][0].height)
P=[None]*len(tiles)
for i in order:
    f=tiles[i][0]
    if x+f.width>W:x=0;y+=sh+2;sh=0
    P[i]=(x,y);x+=f.width+2;sh=max(sh,f.height)
H=y+sh;atl=Image.new('RGBA',(W,H))
for i,(f,ax,ay,nm,key) in enumerate(tiles):atl.alpha_composite(f,P[i])
atl.save('/home/user/kakebu/game-dev/newassets/gv44.webp',quality=84,method=6)
def F9(i):
    f,ax,ay,nm,key=tiles[i];px,py=P[i];return [int(px),int(py),round(f.width/ST,1),round(f.height/ST,1),round(float(ax)/ST,1),round(float(ay)/ST,1),26,f.width,f.height]
out={}
for nm in ['fking','gkeeper','fgolem','ghoul']:
    out[nm]={'%d_%d'%k:F9(i) for k,i in J[nm].items()}
def F6(i):
    f,ax,ay,nm,key=tiles[i];px,py=P[i];return [int(px),int(py),f.width,f.height,round(float(ax),1),round(float(ay),1),"gv44"]
out['fin']=[F6(i) for i in J['fin']]
out["sl"]=[[int(P[i][0]),int(P[i][1]),tiles[i][0].width,tiles[i][0].height] for i in J['sl']]
json.dump(out,open('/home/user/kakebu/game-dev/art44/gv44.json','w'),separators=(',',':'))
import os;print(W,H,os.path.getsize('/home/user/kakebu/game-dev/newassets/gv44.webp')//1024,'KB')
for nm in ['fking','gkeeper','fgolem','ghoul']:print(nm,out[nm]['0_0'],len(out[nm]))
