# 전멸 장판 그림 (HAN 20:47/20:48): 안전한 원 = boss_wipe_fx2.png 1줄(금색 진하게), 불·뼈·얼음 = boss_wipe_fx.png 2~4줄
# 칸 위로 몇 px 넘친 것은 이어진 모양으로 자름 · 불 4번 칸 위쪽 잘린 것은 흐리게 · 한 줄은 같은 발 위치 · 그림은 줄이기만
import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
ST=1.4
A=np.array(Image.open('/mnt/project-files/art/boss_wipe_fx.png').convert('RGBA')).astype(np.float32)
B=np.array(Image.open('/mnt/project-files/art/boss_wipe_fx2.png').convert('RGBA')).astype(np.float32)
A[A[...,3]<30]=0;B[B[...,3]<30]=0
tiles=[];out={}
def cells(im,cs,r):
    H=im.shape[0];fr=[]
    lab,n=nd.label(im[...,3]>0);obj=nd.find_objects(lab)
    for c in range(6):
        x0,x1=int(c*cs),int((c+1)*cs);y0,y1=int(r*cs),int((r+1)*cs)
        m=np.zeros(im.shape[:2],bool)
        for i,sl in enumerate(obj):
            if sl is None:continue
            cy=(sl[0].start+sl[0].stop)/2;cx=(sl[1].start+sl[1].stop)/2
            # 모양의 아래쪽(발)이 이 칸 안이면 이 칸 것
            by=sl[0].stop-1
            if x0<=cx<x1 and y0<=by<y1:m[sl]|=(lab[sl]==i+1)
        a=im.copy();a[~m]=0;fr.append((a,x0,y0))
    return fr
def addrow(name,fr,k,fade=None):
    ys=[];xs=[]
    for a,x0,y0 in fr:
        yy,xx=np.nonzero(a[...,3]);ys+= [yy.min()-y0,yy.max()-y0];xs+=[xx.min()-x0,xx.max()-x0]
    Y0,Y1,X0,X1=min(ys),max(ys)+1,min(xs),max(xs)+1
    # 발 = 아래쪽 바닥 가운데
    for i,(a,x0,y0) in enumerate(fr):
        c=a[y0+Y0:y0+Y1,x0+X0:x0+X1].copy()
        if fade and i in fade:
            yy=np.nonzero(c[...,3].max(1))[0];t=yy.min();L=18
            for j in range(L):c[t+j,:,3]*=j/L
        img=Image.fromarray(c.clip(0,255).astype(np.uint8));W,H=max(1,round(img.width*k*ST)),max(1,round(img.height*k*ST))
        tiles.append((name,img.resize((W,H),Image.LANCZOS),(X1-X0)/2*k*ST,(Y1-Y0)*k*ST))
# 원: 지름 110 -> 그리는 반경 55 (가로 기준)
fr=cells(B,416,0);
for a,x0,y0 in fr:
    al=a[...,3]>0;a[...,0]=np.where(al,np.minimum(255,a[...,0]*1.08+20),0);a[...,1]=np.where(al,np.minimum(255,a[...,1]*.92+8),0);a[...,2]=np.where(al,a[...,2]*.45,0);a[...,3]=np.minimum(255,a[...,3]*1.35)
ws=[np.nonzero(a[...,3].max(0))[0] for a,_,_ in fr];wmax=max(w.max()-w.min()+1 for w in ws)
K=110/wmax*1.5/ST*ST/1.5  # 가로 110 유닛 (HD 165)
addrow('ring',fr,110*1.5/wmax/ST*1.0/1.0/1.5*1.5/1.0/ST*ST)
for nm,r,fd in (('fire',1,[3,4]),('bone',2,None),('ice',3,None)):
    f=cells(A,256,r);wm=max((lambda w:w.max()-w.min()+1)(np.nonzero(a[...,3].max(0))[0]) for a,_,_ in f)
    addrow(nm,f,48*1.5/wm/ST,fd)   # 분출 하나 가로 약 48 유닛
W=2048;x=y=sh=0;pos=[]
for n,f,ax,ay in tiles:
    if x+f.width>W:x=0;y+=sh+2;sh=0
    pos.append((x,y));x+=f.width+2;sh=max(sh,f.height)
atl=Image.new('RGBA',(W,y+sh))
for (n,f,ax,ay),(px,py) in zip(tiles,pos):
    atl.alpha_composite(f,(px,py));out.setdefault(n,[]).append([px,py,f.width,f.height,round(ax,1),round(ay,1)])
atl.save('/home/user/kakebu/game-dev/newassets/wp43.webp',quality=90,method=6)
json.dump({'st':ST,'f':out},open('/home/user/kakebu/game-dev/art43/wp43.json','w'),separators=(',',':'))
print(atl.size,{k:[(v[2],v[3]) for v in L][:3] for k,L in out.items()})
