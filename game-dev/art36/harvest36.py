# 수확 (v12.36.2, HAN): art/skill_scythe2.png → newassets/hv36.webp + art36/hv36.json, 아이콘 icons.webp 58번 칸
# 휘기(bend)·손잡이 얇게(slim)는 /mnt/project-files/v12362/harvest_test4.py 그대로. 휜 낫은 미리 구워 둠 (휨 0~72도, 7단계 x 기본/강화)
import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
A='/mnt/project-files/art/'
im=Image.open(A+'skill_scythe2.png').convert('RGBA');a=np.array(im);a[...,3]=np.where(a[...,3]<60,0,a[...,3]);a[905:]=0;im=Image.fromarray(a)
def biggest(c):
    b=np.array(c);l,n=nd.label(b[...,3]>0,np.ones((3,3)));s=nd.sum(b[...,3]>0,l,range(1,n+1));b[l!=1+int(np.argmax(s))]=0;return Image.fromarray(b)
def piv(c,px,py,R=350):
    o=Image.new('RGBA',(2*R,2*R));o.paste(c,(R-px,R-py));return o
NK=125-316
def slim(c):
    b=np.array(c);o=b.copy();cx=351
    for y in range(350+NK-10,700):
        h=y-(350+NK-10);f=1-.52*min(1,h/70)
        if y>350-28:f=.62
        xs=np.arange(700);src=np.round(cx+(xs-cx)/f).astype(int);ok=(src>=0)&(src<700)&(abs(xs-cx)<110*f+4)
        if y<350-120:
            ok&=xs<cx+75;keep=xs>=cx+75
        else:keep=np.zeros(700,bool)
        r=np.zeros_like(b[y]);r[ok]=b[y][src[ok]];r[keep]=b[y][keep];o[y]=r
    return Image.fromarray(o)
def bend(c,F):
    if abs(F)<1:return c
    b=np.array(c);L=-NK;f=np.radians(F);R=L/f
    yy_,xx_=np.mgrid[0:700,0:700]
    head=(yy_<350+NK)|(abs(xx_-351)>75)&(yy_<350-110)
    hd=np.zeros_like(b);hd[head]=b[head];bb=b.copy();bb[head]=0
    X=(xx_-350).astype(float);Y=(350-yy_).astype(float)
    dx=R-X;sg=np.sign(R);rr=np.hypot(dx,Y);th=np.arctan2(Y,dx*sg)
    s_=th*abs(R);u=(abs(R)-rr)*sg
    s_=np.where(Y<0,Y,s_);u=np.where(Y<0,X,u)
    sx=np.round(350+u).astype(int);sy=np.round(350-s_).astype(int)
    ok=(sx>=0)&(sx<700)&(sy>=350+NK-1)&(sy<700)
    o=np.zeros_like(b);o[ok]=bb[sy[ok],sx[ok]];o=Image.fromarray(o)
    nx=R*(1-np.cos(f));ny=R*np.sin(f)
    h=Image.fromarray(hd).rotate(-F,Image.BICUBIC,center=(350,350+NK),translate=(int(round(nx)),int(round(L-ny))))
    o.alpha_composite(h);return o
sc=[slim(piv(biggest(im.crop((384*i,0,384*i+384,335))),180,316)) for i in range(3)]
K=.8   # 게임 캔버스 px = 월드 x2, 시험 GIF 의 낫 크기 .40 → .80 (원본보다 작음)
BL=[0,-12,-24,-36,-48,-60,-72]
tiles=[];names=[]
def add(nm,img,px,py,k):
    w,h=img.size;img=img.resize((max(1,round(w*k)),max(1,round(h*k))),Image.LANCZOS);bb=img.getbbox();t=img.crop(bb)
    tiles.append(t);names.append((nm,px*k-bb[0],py*k-bb[1]))
for e,src in (('n',sc[0]),('e',sc[2])):
    for i,B in enumerate(BL):add(f'{e}{i}',bend(src,B),350,350,K)
for i in range(4):add(f't{i}',piv(im.crop((384*i+20,338,384*i+395,662)),190,150),350,350,1)  # 잔상: 원본 크기 그대로
for i,(x0,x1) in enumerate(((770,1145),(1170,1536))):add(f'x{i}',biggest(im.crop((x0,665,x1,905))) if False else im.crop((x0,665,x1,905)),(x1-x0)/2,120,.34)
for i,(x0,x1) in enumerate(((0,380),(384,764))):add(f'b{i}',im.crop((x0,665,x1,905)),(x1-x0)/2,120,.3)
W=2048;x=y=rh=0;pos=[]
for t in tiles:
    if x+t.width>W:x=0;y+=rh+1;rh=0
    pos.append((x,y));x+=t.width+1;rh=max(rh,t.height)
AT=Image.new('RGBA',(W,y+rh));[AT.paste(t,p) for t,p in zip(tiles,pos)]
AT.save('/home/user/kakebu/game-dev/newassets/hv36.webp',quality=92,alpha_quality=100,method=6)
J={nm:[p[0],p[1],t.width,t.height,round(px,1),round(py,1)] for (nm,px,py),t,p in zip(names,tiles,pos)};J['_BL']=BL
json.dump(J,open('/home/user/kakebu/game-dev/art36/hv36.json','w'),separators=(',',':'))
# 아이콘: 강화 낫 (예전 아이콘과 같은 바탕·빛)
from PIL import ImageDraw,ImageFilter
ic=Image.open('/home/user/kakebu/game/assets/icons.webp').convert('RGBA')
c=biggest(im.crop((768,0,1152,335)));c=c.crop(c.getbbox());c.thumbnail((42,42),Image.LANCZOS)
t=Image.new('RGBA',(48,48),(0,0,0,0));ImageDraw.Draw(t).rounded_rectangle((0,0,47,47),6,fill=(22,16,30,255))
gl=Image.new('RGBA',(48,48),(0,0,0,0));ImageDraw.Draw(gl).ellipse((8,8,40,40),fill=(120,60,180,90));gl=gl.filter(ImageFilter.GaussianBlur(6));t.alpha_composite(gl)
t.alpha_composite(c,((48-c.width)//2,(48-c.height)//2))
ic.paste(t,(4*48,6*48));ic.save('/home/user/kakebu/game-dev/newassets/icons.webp',lossless=True)
print('atlas',AT.size,len(tiles))
