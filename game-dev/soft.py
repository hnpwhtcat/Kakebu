import json,subprocess,io,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as GF
d=json.load(open('/tmp/k.json'));A='/home/claude/kakebu/game/assets/'
def src(n):return Image.open(io.BytesIO(subprocess.check_output(['git','-C','/home/claude/kakebu','show',f'959e574:game/assets/{n}.webp']))).convert('RGBA')
def soft(c,r,glow,rock=0,flat=0,dk=.28):
    a=np.asarray(c).astype(float)/255;al=a[...,3];rgb=a[...,:3];m=rgb.max(2)
    k=np.clip((m-dk)/.55,0,1);k=k*k*(3-2*k)          # dark outline fades out, bright core stays
    keep=None
    if rock:
        hot=np.clip((rgb[...,0]-rgb[...,2]-.3)/.25,0,1)*np.clip((m-.45)/.25,0,1);keep=al*(1-hot)*(np.mgrid[0:al.shape[0],0:al.shape[1]][0]>al.shape[0]-rock);k=hot
    al2=al*k;pm=np.dstack([rgb*al2[...,None],al2])
    b=lambda s:np.dstack([GF(pm[...,i],s) for i in range(4)])
    s1=b(r);g=b(glow)*.55                                # soft body over a wide faint glow
    o=s1+g*(1-s1[...,3:4])
    if keep is not None:o=o+np.dstack([rgb*keep[...,None],keep])*(1-s1[...,3:4])
    oa=np.clip(o[...,3],0,1);col=np.where(oa[...,None]>1e-3,o[...,:3]/np.maximum(oa[...,None],1e-3),0)
    h,w=oa.shape;e=3;yy,xx=np.mgrid[0:h,0:w];ed=1 if flat else np.clip(np.minimum.reduce([xx,yy,w-1-xx,h-1-yy])/e,0,1);oa=oa*ed
    return Image.fromarray((np.dstack([np.clip(col,0,1),oa])*255).round().astype('uint8'),'RGBA')

import re
T=json.load(open('/tmp/tabs.json'));SF=T['SFXM'];OLD=Image.open('/tmp/s2_84b346d.png').convert('RGBA')
def sv(im,n):im.save(A+n+'.webp',lossless=True,quality=90,method=4)
def auto(w,h):return max(.5,min(1.3,min(w,h)/90*1.3))
def do(im,fr,**k):
    for f in fr:
        b=(f[0],f[1],f[0]+f[2],f[1]+f[3]);r=k.get('r') or auto(f[2],f[3]);im.paste(soft(im.crop(b),r,r*3,**{q:v for q,v in k.items() if q!='r'}),b)
im=src('sfx')
for g in('fexp','met','mimp','bfire','fb'):do(im,SF[g])
sv(im,'sfx');im=src('sfx2')
for g in('hpil','hwig','hclaw','efb','efbx'):do(im,SF[g])
do(im,SF['hwall'],flat=1)
for g in('hmet','himp'):do(im,SF[g],rock=999)
sv(im,'sfx2');im=src('kl')
for g,r in(('fxFS',1.3),('fxFW',1.2),('fxFH',1.3),('fxF',1.1),('fxR',.9)):do(im,[f[1:5] for f in T['KLF'][g]],r=r)
do(im,[f[1:5] for f in T['KLF']['fxRN']],r=.8,rock=999)
sv(im,'kl');im=src('anim17');do(im,T['SWF3']['lfire'],rock=999);sv(im,'anim17')
im=src('drag');do(im,T['DRGM']['fl'],r=1.2);sv(im,'drag')
# ---- anim18
P=[];SW4={};
def add(n,c,ax,ay):P.append([n,c,ax,ay])
S=Image.open('/mnt/user-data/uploads/b060bb5f-image.png').convert('RGBA');cw=S.width//4;H=0
al=np.asarray(S)[...,3]>120;base=1224*S.height//1456
ys=np.nonzero(al[:, :cw].any(1))[0];top,bot=ys.min(),ys.max();xs=np.nonzero(al[:, :cw].any(0))[0];cx=(xs.min()+xs.max())/2;k=124/(bot-top)
print('tower',top,bot,cx,k)
def tint(c,col):
    a=np.asarray(c).astype(float);m=a[...,:3].max(2)/255;off=np.asarray(small[0]).astype(float)[...,:3].max(2)/255 if c.size==small[0].size else 0
    g=np.clip((m-off)*1.25,0,1)[...,None];col=np.array(col,float);hot=np.clip((m-.8)/.2,0,1)[...,None]*.75
    lit=col*(1-hot)+255*hot;a[...,:3]=a[...,:3]*(1-g)+lit*g*np.clip(m[...,None]*1.25,0,1)+0
    return Image.fromarray(np.clip(a,0,255).round().astype('uint8'),'RGBA')
small=[]
for i in range(4):
    c=S.crop((i*cw,0,(i+1)*cw,S.height));p=np.asarray(c).astype(float);p[...,:3]*=p[...,3:]/255;ch=[Image.fromarray(p[...,q].round().astype('uint8')) for q in range(4)]
    w,h=round(cw*k),round(S.height*k);z=np.dstack([np.asarray(q.resize((w,h),Image.LANCZOS)) for q in ch]).astype(float);z[...,:3]=np.where(z[...,3:]>0,z[...,:3]*255/np.maximum(z[...,3:],1),0);z=np.clip(z,0,255)
    if i!=2:z[...,3]=np.where(z[...,3]<60,0,z[...,3])
    small.append(Image.fromarray(z.round().astype('uint8'),'RGBA'))
for n,col in(('R',(255,70,48)),('B',(80,160,255)),('Y',(255,200,70))):
    for i in range(4):add('tw'+n,tint(small[i],col) if i in(1,2) else small[i],cx*k,bot*k)
Fm=Image.open('/mnt/user-data/uploads/f2c42330-image.png').convert('RGB');fw=256
def unblack(c):
    a=np.asarray(c).astype(float)/255;m=a.max(2);al=np.clip((m-.03)/.97,0,1)**1.35*np.clip(.72+m*.5,0,1);return Image.fromarray((np.dstack([a/np.maximum(m,1e-3)[...,None],al])*255).round().astype('uint8'),'RGBA')
for n,y0,y1,by,s in(('fbig',0,440,372,.3),('fsml',445,720,634,.3),('fcrk',760,960,868,.36)):
    for i in range(6):
        c=unblack(Fm.crop((i*fw,y0,(i+1)*fw,y1)));p=np.asarray(c).astype(float);p[...,:3]*=p[...,3:]/255
        w,h=round(fw*s),round((y1-y0)*s);z=np.dstack([np.asarray(Image.fromarray(p[...,q].round().astype('uint8')).resize((w,h),Image.LANCZOS)) for q in range(4)]).astype(float);z[...,:3]=np.where(z[...,3:]>0,z[...,:3]*255/np.maximum(z[...,3:],1),0)
        yy=np.mgrid[0:h,0:w];e=np.clip(np.minimum.reduce([yy[1],w-1-yy[1],yy[0],h-1-yy[0]])/5,0,1);z[...,3]*=e;z=np.clip(z,0,255)
        add(n,Image.fromarray(z.round().astype('uint8'),'RGBA'),[128]*6 and 128*s,(by-y0)*s)
# ROCKS 산사태: 쓰는 크기마다 원본에서 따로 줄여 놓는다 (게임에서 늘리지 않는다)
def cut(path,cols,rows):
    S=Image.open(path).convert('RGBA');cw,ch=S.width//cols,S.height//rows;return [[S.crop((i*cw,j*ch,(i+1)*cw,(j+1)*ch)) for i in range(cols)] for j in range(rows)]
def rs(c,k):
    p=np.asarray(c).astype(float);p[...,3]=np.where(p[...,3]<10,0,p[...,3]);p[...,:3]*=p[...,3:]/255;w,h=round(c.width*k),round(c.height*k)
    z=np.dstack([np.asarray(Image.fromarray(p[...,q].round().astype('uint8')).resize((w,h),Image.LANCZOS)) for q in range(4)]).astype(float);z[...,:3]=np.where(z[...,3:]>0,z[...,:3]*255/np.maximum(z[...,3:],1),0)
    g=np.clip(z,0,255);l=g[...,:3];b=np.dstack([GF(l[...,i],.8) for i in range(3)]);g[...,:3]=np.clip(l+(l-b)*.45,0,255)
    return Image.fromarray(g.round().astype('uint8'),'RGBA')
A2=cut('/mnt/user-data/uploads/cef05e56-image.png',4,3);A1=cut('/mnt/user-data/uploads/fb975188-image.png',4,3)
# 시트2: 칸 576, 흙판 가운데 y 455/576 · 시트1: 칸 384x341, 밑동 y ~ 292
for tag,px in(('a',58),('b',84),('c',118)):
    for r,n in((0,'er'),(1,'em')):
        for i in range(4):k=px/525;add(n+tag,rs(A2[r][i],k),288*k,462*k)
for i in range(4):k=150/525;add('ebst',rs(A2[2][i],k),288*k,462*k)
for i,(cx,by) in enumerate(((197,296),(199,292),(188,292),(187,300))):
    for tag,px in(('b',78),('c',112)):k=px/330;add('el'+tag,rs(A1[1][i],k),cx*k,by*k)
for i in range(4):k=104/345;add('ebls',rs(A1[2][i],k),[190,190,190,190][i]*k,285*k)
LOST={}
for g in('flbs','flhit','flig','impS','impR','impL','impX'):
    LOST[g]=[]
    for f in SF[g]:
        c=OLD.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]));r=auto(f[2],f[3])
        c=soft(c,.55,1.6,rock=999) if g in('impS','impR','impL') else soft(c,max(.7,r),max(.7,r)*3)
        P.append(['!'+g,c,0,0])
def ice(c,all=1):
    # 노란 전기 → 흰 심지에 하늘색 가지
    a=np.asarray(c).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];m=a[...,:3].max(2)/255;w=np.clip((b/np.maximum(a[...,:3].max(2),1)-.55)/.35,0,1)[...,None]
    sky=np.array([95,195,255.]);n=(sky*(1-w)+np.array([245,252,255.])*w)*np.clip(m*1.05,0,1)[...,None]
    k=1. if all else np.clip((np.minimum(r,g)-b-25)/40,0,1)[...,None];a[...,:3]=a[...,:3]*(1-k)+n*k
    return Image.fromarray(np.clip(a,0,255).round().astype('uint8'),'RGBA')
NX=src('nfx');NF=json.load(open('/tmp/nfm.json'))
for g in('zb','zs'):
    LOST[g+'B']=[]
    for f in NF[g]:P.append(['!'+g+'B',ice(NX.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]))),0,0])
S1=src('sfx');LOST['glit']=[]
for f in SF['glit']:P.append(['!glit',ice(S1.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]))),0,0])
RAW=['pud0','pud1','pud2','pud3','pudS','pudSp','pudE','lgW','lgSt','dpVx','dpImp','dpCh','dpTa','dpMk','dpBu','bpG','bpS','bpH','umist']
for g in RAW:
    LOST[g]=[]
    for f in SF[g]:
        c=OLD.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]));P.append(['!'+g,ice(c) if g=='lgSt' else ice(c,0) if g=='pudE' else c,0,0])
o=Image.new('RGBA',(1024,3000));x=y=h=0
for n,c,ax,ay in P:
    if n[0]!='!':
        b=c.getbbox() or (0,0,1,1);c=c.crop(b);ax-=b[0];ay-=b[1]
    if x+c.width+2>1024:x=0;y+=h+2;h=0
    o.paste(c,(x,y));h=max(h,c.height)
    if n[0]=='!':LOST[n[1:]].append([x,y,c.width,c.height,4])
    else:SW4.setdefault(n,[]).append([x,y,c.width,c.height,round(ax,1),round(ay,1)])
    x+=c.width+2
o=o.crop((0,0,1024,y+h+1));sv(o,'anim18');json.dump({'SW4':SW4,'LOST':LOST},open('new23.json','w'));print(o.size,{k:v[1] for k,v in SW4.items()})
b=Image.new('RGBA',o.size,(80,92,60,255));b.alpha_composite(o);b.save('/tmp/a18.png')
