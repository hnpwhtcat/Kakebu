# 맵 구조물 그림 교체: struct.webp 아래에 새 조각을 붙이고 STM 의 좌표만 바꾼다 (충돌점은 그대로, 밀도 D=2)
import json,re,io,subprocess,os,numpy as np
from PIL import Image,ImageOps
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__));W=os.path.dirname(H);R=os.path.dirname(W);A='/mnt/project-files/art/quality1/'
import sys;sys.path.insert(0,H);from slice import rows,cols
src=subprocess.run(['git','-C',R,'show','HEAD:game/index.html'],capture_output=True,text=True,check=True).stdout
i=src.find('const STM=');STM,_=json.JSONDecoder().raw_decode(src[i+10:])
ST=Image.open(io.BytesIO(subprocess.run(['git','-C',R,'show','HEAD:game/assets/struct.webp'],capture_output=True,check=True).stdout)).convert('RGBA')
def bbox(a):
    m=a[...,3]>20;lab,n=nd.label(nd.binary_dilation(m,iterations=4))
    if n>1:
        sz=nd.sum(m,lab,range(1,n+1));keep=[j+1 for j,v in enumerate(sz) if v>sz.max()*.04];m=m&np.isin(lab,keep);a=a.copy();a[~m]=0
    ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];return a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def grid(f,spec):
    im=np.asarray(Image.open(A+f).convert('RGBA'));al=im[...,3];out={}
    for r,((y0,y1),n) in enumerate(zip(rows(al,len(spec)),spec)):
        for c,(x0,x1) in enumerate(cols(al[y0:y1],n)):out[(r,c)]=bbox(im[y0:y1,x0:x1])
    return out
def boxes(f,B):
    im=np.asarray(Image.open(A+f).convert('RGBA'));return {k:bbox(im[y0:y1,x0:x1]) for k,(x0,y0,x1,y1) in B.items()}
RU=grid('ruin_wall.png',[4,4,4]);HO=grid('hooded_statue.png',[7])
s=2.269;FR=boxes('frost_wall.png',{k:tuple(int(v*s) for v in b) for k,b in {(0,0):(30,25,340,195),(0,1):(395,25,705,195),(0,2):(763,25,1070,195),(1,0):(110,198,255,478),(1,1):(440,255,640,478),(1,2):(800,280,1005,478),(2,0):(65,492,155,722),(2,1):(245,520,415,722),(2,2):(450,520,650,722),(2,3):(675,525,870,722),(2,4):(890,560,1070,722)}.items()})
s=2.4436;FE=boxes('fences.png',{k:tuple(int(v*s) for v in b) for k,b in {'I0':(20,100,260,282),'I1':(280,100,527,282),'I4':(930,120,1077,282),'W0':(20,395,262,560),'W1':(290,395,530,560)}.items()})
def comp(V,Hz,strip):  # ∪ 모서리: 위에서 내려온 세로 벽 + 가로 벽
    vh=int(V.shape[0]*strip);hw=int(Hz.shape[1]*.62);c=np.zeros((vh+Hz.shape[0],max(hw,V.shape[1]),4),np.uint8)
    c[vh:,:hw]=Hz[:,:hw];top=V[:vh+int(Hz.shape[0]*.25)];m=top[...,3]>0;reg=c[:top.shape[0],:top.shape[1]];reg[m]=top[m];return c
CB_P=comp(RU[(2,0)],RU[(0,0)],.62);CB_I=comp(FR[(2,0)],FR[(0,0)],.66)
D=2
def fit(a,k,mode='w',flip=False,pv=None,target=None):
    old=STM[k];im=Image.fromarray(a);
    if flip:im=ImageOps.mirror(im)
    tw=(target or old[2 if mode=='w' else 3])*D;s=tw/(im.width if mode=='w' else im.height);s=min(s,1.0)
    im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS);return (k,im,pv)
P=[]
for k,a in [('pw1',RU[(0,0)]),('pwh',RU[(0,1)]),('pwc',RU[(0,2)]),('pwe',RU[(1,3)]),('pw2',FE['W0']),('pwl',FE['W1']),('pr1',RU[(0,3)]),('pr3',RU[(1,2)]),('pr4',RU[(0,3)])]:P.append(fit(a,k))
for k,a in [('pil0',RU[(1,0)]),('pil1',RU[(1,0)]),('pil2',RU[(1,1)]),('pil3',RU[(1,1)]),('pil4',RU[(1,3)])]:P.append(fit(a,k,'h',target=74))
for k in ['pil5','pil6']:P.append(fit(RU[(1,2)],k,'w',pv=.14,target=78))
# 세로 벽 두께를 모서리(ㄱ자)의 세로 줄 두께와 맞춘다
_sw=RU[(2,0)].shape[1]/RU[(2,1)].shape[1]*STM['pctl'][2]   # 세로 조각 폭(예전 px 단위)
for k in ['pv1','pv2','pv3']:P.append(fit(RU[(2,0)],k,target=_sw))
P+= [fit(RU[(2,1)],'pctl'),fit(RU[(2,1)],'pctr',flip=True),fit(CB_P,'pcbl',target=_sw*CB_P.shape[1]/RU[(2,0)].shape[1]),fit(CB_P,'pcbr',flip=True,target=_sw*CB_P.shape[1]/RU[(2,0)].shape[1])]
for k,a in [('gw1',FE['I0']),('gf1',FE['I0']),('gwh',FE['I1']),('gfb',FE['I1']),('gwe',FE['I4']),('gpo',FE['I4'])]:P.append(fit(a,k))
for j in range(4):STM['hs%d'%j]=[0,0,0,0,[],17];P.append(fit(HO[(0,j)],'hs%d'%j,'h',target=74))
for k,c in [('ang0',0),('ang1',0),('ang2',4),('ang3',4),('ang4',4)]:P.append(fit(HO[(0,c)],k,'h',target=74))
for k in ['ang5','ang6']:P.append(fit(HO[(0,5)],k,'w',pv=.2,target=74))
for k,a in [('iw1',FR[(0,0)]),('if1',FR[(0,0)]),('iwh',FR[(0,1)]),('ifb',FR[(0,2)]),('iwe',FR[(1,2)]),('ipo',FR[(1,0)]),('it1',FR[(1,0)]),('it2',FR[(1,1)]),('ig1',FR[(2,3)]),('ig2',FR[(2,4)]),('ig3',FR[(0,2)]),('ig4',FR[(2,4)])]:P.append(fit(a,k))
for k in ['iv1','iv2','iv3','iv4','iv5']:P.append(fit(FR[(2,0)],k,target=28))
P+= [fit(FR[(2,1)],'ictl'),fit(FR[(2,1)],'ictr',flip=True),fit(CB_I,'icbl'),fit(CB_I,'icbr',flip=True)]
# 붙이기
y=ST.height+2;x=0;rh=0;pos={}
for k,im,pv in sorted(P,key=lambda t:-t[1].height):
    if x+im.width>2048:y+=rh+2;x=0;rh=0
    pos[k]=(x,y);x+=im.width+2;rh=max(rh,im.height)
out=Image.new('RGBA',(2048,y+rh+2),(0,0,0,0));out.paste(ST,(0,0))
for k,im,pv in P:
    a=np.asarray(im).copy();a[a[...,3]<10]=0;out.alpha_composite(Image.fromarray(a),pos[k])
    o=STM[k];pts=o[4] if len(o)>4 else [];opv=o[5] if len(o)>5 else 0
    npv=round(im.width*pv,1) if pv is not None else round(opv*im.width/max(1,o[2]),1)
    STM[k]=[pos[k][0],pos[k][1],im.width,im.height,pts,npv,D]
os.makedirs(W+'/newassets',exist_ok=True);out.save(W+'/newassets/struct.webp',lossless=True,quality=100,method=6)
json.dump(STM,open(W+'/st35.json','w'),separators=(',',':'));print('struct',out.size,len(P))
