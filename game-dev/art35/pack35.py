# frames -> newassets/anim23.webp (+anim24) , art35.json (ANIM 바꿈/추가, Q35 이펙트표) , newassets/q35.webp (이펙트)
import json,os,numpy as np
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__));W=os.path.dirname(H)
J=json.load(open(H+'/frames.json'));J34=json.load(open(W+'/art34/frames.json'))
def down(im,s):
    assert s<=1.0001,'키우지 않는다';w,h=max(1,round(im.width*s)),max(1,round(im.height*s))
    a=np.asarray(im.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA')).copy();a[...,3][a[...,3]<10]=0;a[a[...,3]==0]=0;return Image.fromarray(a,'RGBA')
def feet(a,c0=None,hw=None):
    al=a[...,3].astype(float);n=max(2,int(al.shape[0]*.12));b=al[-n:].sum(0);xs=np.arange(al.shape[1])
    if b.sum()==0:return al.shape[1]/2
    c=(b*xs).sum()/b.sum()
    if hw:
        m=(xs>c-hw)&(xs<c+hw);bb=b*m
        if bb.sum()>0:c=(bb*xs).sum()/bb.sum()
    return c
# 이름: 세계 키(서 있는 그림), 주인공 = 44
WH={'iknight':60,'gguard':58,'mFrost':44,'mking':58,'fsoldier':44,'fassn':44,'bloat':50,'fhero':80,'hDrum':52,'mImp':40,'mDig':44,'mSquire':46,'mPriest':44,
    'mIce':44,'mWraith':48,'mXbow':44,'mWisp':38,'mArcher':46,'sKnight':58,'yeti':50,'yetiE':60,'fmage':46,'iblade':44,'ibrute':66}
PRL={'fassn':(12,4),'mXbow':(28,4),'mArcher':(30,4),'fhero':(54,3)}  # 투사체: 세계 길이, 쓸 칸 수
items=[];ANIM={}
def addchar(name,G,load,rowkeys,wh):
    idle=G['idle'][:4];ih=np.median([f['h'] for f in idle]);s=3*wh/ih
    hw=np.median([f['w'] for f in idle])*.3;A={}
    for rn in rowkeys:
        L0=G[rn];
        if rn=='idle':L0=L0[:4]
        if rn=='_':continue
        if rn=='pr':
            wl,nn=PRL[name];L=[]
            for f in L0[:nn]:
                im=load(f);sp=min(1,3*wl/max(im.width,im.height));im=down(im,sp);it={'im':im,'ax':im.width/2,'ay':im.height/2};items.append(it);L.append(it)
            A[{'fassn':'_S','fhero':'prN'}.get(name,'pr')]=L;continue
        base=max(f['by'] for f in L0);L=[]
        for f in L0:
            src=load(f);im=down(src,s);a=np.asarray(src);fx=feet(a,None,hw)
            it={'im':im,'ax':fx*s,'ay':(base-f['y'])*s};items.append(it);L.append(it)
        A[rn]=L
    ANIM[name]=A
for k,wh in WH.items():
    G=J[k];addchar(k,G,lambda f,k=k:Image.open(H+f'/frames/{k}/{f["f"]}').convert('RGBA'),list(G.keys()),wh)
ANIM['fassnS']={'pr':ANIM['fassn'].pop('_S')}
# 서리 마법사 얼음창: 날아가는 4칸 + 부딪힘 6칸 (ANIM.fmage.pr, nf=4)
L=[]
for rn,wl in [('sp',30),('si',26)]:
    for f in J['ifx'][rn]:
        im=Image.open(H+f'/frames/ifx/{f["f"]}').convert('RGBA');im=down(im,min(1,3*wl/max(im.width,im.height)));it={'im':im,'ax':im.width/2,'ay':im.height/2};items.append(it);L.append(it)
ANIM['fmage']['pr']=L
# 성채 근위병·강철 방패병: art34 프레임을 더 크게
def g34(sh,names):
    G={};R=J34[sh]
    for rn,row in zip(names,R):G[rn]=[dict(f,by=f.get('by',f['y']+f['h']) if 'y' in f else f['h']) for f in row if f]
    return G
for name,sh,wh in [('cguard','guard',59),('rshield','robot',64)]:
    names=['idle','walk','atk','guard','hit','death'];R=J34[sh];G={}
    for rn,row in zip(names,R):
        L=[]
        for f in row:
            if not f:continue
            a=np.asarray(Image.open(W+'/art34/frames/'+f['f']));L.append({'f':f['f'],'w':a.shape[1],'h':a.shape[0],'y':0,'by':a.shape[0]})
        G[rn]=L
    addchar(name,G,lambda f:Image.open(W+'/art34/frames/'+f['f']).convert('RGBA'),names,wh)
# 이펙트
FX={};fitems=[]
def efx(key,grp,rn,i,wpx,anc='c'):
    f=J[grp][rn][i];im=Image.open(H+f'/frames/{grp}/{f["f"]}').convert('RGBA');im=down(im,min(1,wpx/im.width))
    ax,ay=(im.width/2,im.height/2) if anc=='c' else (im.width*.92,im.height/2)
    it={'im':im,'ax':ax,'ay':ay,'n':key};fitems.append(it);FX[key]=it
for rn in ['tc','tk','tl','ds','dr','dw']:
    for i in range(len(J['tfx'][rn])):efx(rn+str(i),'tfx',rn,i,{'tc':240,'tk':240,'tl':300,'ds':160,'dr':160,'dw':110}[rn])
for rn,w in [('sp',110),('si',120),('sl',160),('hl',200),('br',120)]:
    for i in range(len(J['ifx'][rn])):efx(rn+str(i),'ifx',rn,i,w,'r' if rn=='sp' else 'c')
def pack(L,W0=2048,maxh=4000):
    pages=[];cur=[];y=0;x=0;rh=0
    for it in sorted(L,key=lambda i:-i['im'].height):
        w,h=it['im'].size
        if x+w+1>W0:y+=rh+2;x=0;rh=0
        if y+h>maxh:pages.append((cur,y+rh));cur=[];y=0;x=0;rh=0
        it['x'],it['y']=x,y;it['pg']=len(pages);x+=w+2;rh=max(rh,h);cur.append(it)
    pages.append((cur,y+rh+2));out=[]
    for its,hh in pages:
        o=Image.new('RGBA',(W0,hh),(0,0,0,0))
        for it in its:o.alpha_composite(it['im'],(it['x'],it['y']))
        out.append(o)
    return out
pg=pack(items);os.makedirs(W+'/newassets',exist_ok=True)
for i,o in enumerate(pg):o.save(W+f'/newassets/anim{23+i}.webp',quality=90,alpha_quality=100,method=6)
fp=pack(fitems,1024);assert len(fp)==1;fp[0].save(W+'/newassets/q35.webp',quality=92,alpha_quality=100,method=6)
r=lambda v:round(float(v),1)
OA={n:{k:[[it['x'],it['y'],r(it['im'].width/2),r(it['im'].height/2),r(it['ax']/2),r(it['ay']/2),20+it['pg'],it['im'].width,it['im'].height] for it in L] for k,L in A.items()} for n,A in ANIM.items()}
OF={k:[it['x'],it['y'],it['im'].width,it['im'].height,r(it['ax']),r(it['ay'])] for k,it in FX.items()}
json.dump({'ANIM':OA,'Q35':OF},open(W+'/art35.json','w'),separators=(',',':'))
print('pages',[o.size for o in pg],'fx',fp[0].size,sum(o.size[0]*o.size[1] for o in pg)/1e6,'Mpx')
