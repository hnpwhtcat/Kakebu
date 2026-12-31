# frames/ -> newassets/anim22.webp, newassets/hpfx.webp (기존 그림 아래에 이어 붙임) + art34.json (ANIM/HFM 항목)
# python3 pack.py   (game-dev 의 art34 폴더에서)
import json, os, numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H); R=os.path.dirname(W)
J=json.load(open(H+'/frames.json'))
def load(f): return Image.open(H+'/frames/'+f['f']).convert('RGBA')
def down(im,s):
    w,h=max(1,round(im.width*s)),max(1,round(im.height*s))
    assert s<=1.0001,'키우지 않는다'
    a=np.asarray(im.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA')).copy()
    a[...,3][a[...,3]<10]=0;a[a[...,3]==0]=0
    return Image.fromarray(a,'RGBA')
def feet_x(f):
    a=np.asarray(load(f))[...,3].astype(float); n=max(2,int(a.shape[0]*.12)); b=a[-n:]
    xs=np.arange(a.shape[1]); return f['bx']+(b.sum(0)*xs).sum()/max(1,b.sum())

# ---------- 캐릭터: 이름, 시트, 줄 이름, 서 있을 때 키(논리 단위)
CH=[('cguard','guard',['idle','walk','atk','guard','hit','death'],50),
    ('rshield','robot',['idle','walk','atk','guard','hit','death'],56),
    ('exo','exo',['idle','walk','throw','rit','hit','death'],54)]
items=[];ANIM={}
for name,sh,rows,HL in CH:
    G=J[sh]; idle=[f for f in G[0] if f]
    ih=np.median([f['h'] for f in idle]); s=2*HL/ih
    axc=np.median([feet_x(f) for f in idle])   # 셀 안에서 발 위치(가로)
    A={}
    for rn,row in zip(rows,G):
        L=[]
        for f in row:
            if not f: continue
            im=down(load(f),s); ax=(axc-f['bx'])*s
            it={'im':im,'ax':ax,'ay':im.height,'k':'a'};items.append(it);L.append(it)
        A[rn]=L
    ANIM[name]=A

# ---------- 이펙트 (hpfx 에 붙임)
FX={}
def efx(key,sh,r,c,s,anc='c'):
    f=J[sh][r][c]; im=down(load(f),s)
    if anc=='c': ax,ay=im.width/2,im.height/2
    elif anc=='l': ax,ay=0,im.height/2
    elif anc=='r': ax,ay=im.width,im.height/2
    else: ax,ay=anc(im)
    it={'im':im,'ax':ax,'ay':ay,'k':'f','n':key};items.append(it);FX[key]=it
for c in range(4): efx('hwf%d'%c,'holy',0,c,.14)
for c in range(4): efx('hws%d'%c,'holy',1,c,.24,lambda im:(im.width/2,im.height*.86))
for c in range(4): efx('hwp%d'%c,'holy',2,c,.24)
for c in range(4): efx('hwq%d'%c,'holy',3,c,.24)
r0=J['taunt'][0][0]['w']*.22
for c in range(4): efx('tca%d'%c,'taunt',0,c,.22,lambda im,r0=r0:(r0/2,im.height/2))
for c in range(4): efx('tcs%d'%c,'taunt',1,c,.22,'l')
for c in range(4): efx('tcb%d'%c,'taunt',2,c,.22)
for c in range(4): efx('tch%d'%c,'taunt',3,c,.22,lambda im:(im.width-14,im.height/2))
for c in range(4): efx('tdt%d'%c,'taunt',4,c,.22,'r')
for c in range(4): efx('tsr%d'%c,'taunt',5,c,.34)
# 해골 주사위: 2줄 x 6칸 (윗줄 구르기, 아랫줄 1~6)
from scipy import ndimage as nd
D=Image.open(W+'/art/bone_dice.png').convert('RGBA');da=np.asarray(D)
lab,n=nd.label(da[...,3]>128);obs=[o for o in nd.find_objects(lab) if o[0].stop-o[0].start>200]
obs.sort(key=lambda o:(o[0].start>700,o[1].start))
for i,o in enumerate(obs):
    y0,y1,x0,x1=o[0].start-4,o[0].stop+4,o[1].start-4,o[1].stop+4
    sub=da[y0:y1,x0:x1].copy();m=nd.binary_dilation(lab[y0:y1,x0:x1]==lab[o][lab[o]>0][0],iterations=3);sub[...,3]=sub[...,3]*m
    im=down(Image.fromarray(sub,'RGBA'),.12);key=('dcr%d'%i) if i<6 else ('dcf%d'%(i-5))
    it={'im':im,'ax':im.width/2,'ay':im.height/2,'k':'f','n':key};items.append(it);FX[key]=it

# 블러드 문 컷인: 왼쪽 = 맑은 달, 오른쪽 = 구름에 가린 달. 검은 바탕 -> 투명(빛 번짐은 남김), 가장자리는 부드럽게
M=np.asarray(Image.open(W+'/art/moon.jpg').convert('RGB')).astype(float);hh,ww,_=M.shape
bgc=np.median(np.concatenate([M[:20,:20].reshape(-1,3),M[:20,-20:].reshape(-1,3)]),0)
for i,key in enumerate(['bmA','bmB']):
    a=M[:,i*ww//2:(i+1)*ww//2];up=np.clip((a-bgc)/np.maximum(255-bgc,1),0,1).max(-1);dk=nd.binary_fill_holes(nd.binary_opening(a[...,0]-a[...,2]>40,iterations=3));sat=a.max(-1)-a.min(-1);al=np.maximum(np.clip((up-.025)/.3,0,1),(sat<24)*np.clip((up-.08)/.08,0,1));dk=nd.binary_erosion(dk,iterations=2);al=np.maximum(al,nd.gaussian_filter(dk.astype(float),2))
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];rr=np.hypot((xx-a.shape[1]/2)/a.shape[1],(yy-a.shape[0]/2)/a.shape[0]);al*=np.clip((.5-rr)/.1,0,1)
    q=np.maximum(al,1e-3)[...,None];c=np.clip((a-(1-al[...,None])*bgc)/q,0,255)
    im=down(Image.fromarray(np.dstack([c,al*255]).astype(np.uint8),'RGBA'),256/a.shape[1])
    it={'im':im,'ax':im.width/2,'ay':im.height/2,'k':'f','n':key};items.append(it);FX[key]=it

def pack(L,img,W0=1024):
    y=img.height+2;x=0;rh=0;L=sorted(L,key=lambda i:-i['im'].height);pos=[]
    for it in L:
        w,h=it['im'].size
        if x+w+1>W0: y+=rh+2;x=0;rh=0
        it['x'],it['y']=x,y;x+=w+2;rh=max(rh,h)
    out=Image.new('RGBA',(W0,y+rh+2),(0,0,0,0));out.paste(img,(0,0))
    for it in L: out.alpha_composite(it['im'],(it['x'],it['y']))
    return out
import subprocess,io as _io
_b=lambda f:Image.open(_io.BytesIO(subprocess.run(['git','-C',R,'show','4266ab2:game/assets/'+f],capture_output=True,check=True).stdout)).convert('RGBA')
A22=_b('anim22.webp');HF=_b('hpfx.webp')  # v12.33 원본 위에 이어 붙인다 (지금 저장소 것은 이미 붙인 뒤)
na=pack([i for i in items if i['k']=='a'],A22);nf=pack([i for i in items if i['k']=='f'],HF)
os.makedirs(W+'/newassets',exist_ok=True)
na.save(W+'/newassets/anim22.webp',lossless=True,quality=100,method=6);nf.save(W+'/newassets/hpfx.webp',lossless=True,quality=100,method=6)
r=lambda v:round(v,1)
OA={n:{k:[[it['x'],it['y'],r(it['im'].width/2),r(it['im'].height/2),r(it['ax']/2),r(it['ay']/2),19,it['im'].width,it['im'].height] for it in L] for k,L in A.items()} for n,A in ANIM.items()}
OF={k:[it['x'],it['y'],it['im'].width,it['im'].height,r(it['ax']),r(it['ay'])] for k,it in FX.items()}
json.dump({'ANIM':OA,'HFM':OF},open(W+'/art34.json','w'))
print('anim22',na.size,'hpfx',nf.size,{n:{k:len(v) for k,v in a.items()} for n,a in OA.items()})
