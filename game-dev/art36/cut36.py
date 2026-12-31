# 공성전(검은 왕성) 그림 -> ../newassets36/sg36.webp (구조물·몹, 세계 1 = 3px) + cg36.webp (바닥, 세계 1 = 1.5px) + q36.json
import numpy as np,json,os
from PIL import Image,ImageFilter
from slice36 import auto
A='/mnt/project-files/art/';H=os.path.dirname(os.path.abspath(__file__));OUT=H+'/../newassets36';os.makedirs(OUT,exist_ok=True)
def L(p):return Image.open(A+p).convert('RGBA')
def bbox(im):
    b=im.getbbox();return im.crop(b) if b else im
def grid(im,rows):  # rows: list of column counts per row (equal height bands)
    W,Hh=im.size;R=len(rows);out=[]
    for r,n in enumerate(rows):
        y0,y1=Hh*r//R,Hh*(r+1)//R;row=[]
        for c in range(n):
            x0,x1=W*c//n,W*(c+1)//n;cell=im.crop((x0+2,y0+2,x1-2,y1-2));
            a=np.asarray(cell)[...,3];a=a.copy();cell=bbox(cell);row.append(cell)
        out.append(row)
    return out
def fromauto(p):
    im=L(p);return [[im.crop((x,y,x+w,y+h)) for x,y,w,h in r] for r in auto(A+p)]
def down(im,s):
    assert s<=1.0001,('키우지 않는다',s);w,h=max(1,round(im.width*s)),max(1,round(im.height*s))
    a=np.asarray(im.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA')).copy();a[...,3][a[...,3]<10]=0;a[a[...,3]==0]=0;return Image.fromarray(a,'RGBA')
def tint(im,m):
    a=np.asarray(im).astype(float);a[...,:3]*=m;return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
items={}
def put(k,im,k3,anc='b'):  # k3 = 세계/원본px, 저장 3배
    im=down(im,3*k3);ax=im.width/2;ay=im.height if anc=='b' else im.height/2;items[k]=(im,ax,ay)
# 성문 (4) + 결계 6 + 깨짐 6
g=grid(L('siege/castle_gate.png'),[4,6,6]);GT=np.array([.86,.97,1.04])
for i,f in enumerate(g[0]):put('gate%d'%i,tint(f,GT),.24)
for i,f in enumerate(g[1]):put('bar%d'%i,f,.15)
for i,f in enumerate(g[2]):put('barx%d'%i,f,.15)
# 벽
w=grid(L('castle/walls.png'),[4,4,4,4])
for i,f in enumerate(w[0]):put('wf%d'%i,f,.24)
for i,f in enumerate(w[1]):put('wv%d'%i,f,.24)
for i,f in enumerate(w[2]):put('tw%d'%i,f,.24)
for i,f in enumerate(w[3]):put('wl%d'%i,f,.24)
# 소품
pr=grid(L('castle/props.png'),[5,5,5,5])
for r in range(4):
    for c in range(5):
        if r==3 and c==4:continue  # 꺼진 모닥불은 안 씀
        put('pp%d%d'%(r,c),pr[r][c],.19)
# 봉인 기둥
sp=fromauto('siege/seal_pillar.png')
for i,f in enumerate(sp[0]):put('py%d'%i,f,.2)
for i,f in enumerate(sp[1]):put('pyc%d'%i,f,.2)
for i,f in enumerate(sp[2]):put('pyh%d'%i,f,.2)
for i,f in enumerate(sp[3]):put('pyx%d'%i,f,.2)
put('pyr',sp[4][0],.2)
for i,f in enumerate(sp[5]):put('pyb%d'%i,f,.2,'c')
# 왕좌의 방
tr=fromauto('siege/throne_room.png')
for i,f in enumerate(tr[0]):put('th%d'%i,f,.24)
for i,f in enumerate(tr[1]):put('pl%d'%i,f,.22)
for i,f in enumerate(tr[2]):put('plx%d'%i,f,.22)
for i,f in enumerate(tr[3]):put('dr%d'%i,f,.24)
for i,f in enumerate(tr[4][:4]):put('br%d'%i,f,.17)
put('bn0',tint(tr[4][4],[.7,.5,.54]),.2);put('rug',tr[4][5],.24)
_r=tr[4][5];_b=_r.getbbox();_r=_r.crop(_b);_h=_r.height
put('rugT',_r.crop((0,0,_r.width,int(_h*.35))),.24);put('rugM',_r.crop((0,int(_h*.35),_r.width,int(_h*.65))),.24);put('rugB',_r.crop((0,int(_h*.65),_r.width,_h)),.24)
# 성벽 궁수 (세계 44)
ar=fromauto('siege/wall_archer.png');ka=44/np.median([f.height for f in ar[0]])
for rn,row in zip(['idle','sh','fs','hit','death'],ar[:5]):
    for i,f in enumerate(row):put('ar_%s%d'%(rn,i),f,ka)
for i,f in enumerate(ar[6][1:]):put('fa%d'%i,f,ka,'c')
# 뼈 공성추 (뒤에서 본 모습, 미는 줄 3번 칸 빼기)
rb=grid(L('siege/bone_ram_back.png'),[6,6,2,6,6]);kr=104/np.median([f.height for f in rb[0]])
for i,f in enumerate([rb[0][j] for j in (0,1,3,4,5)]):put('rp%d'%i,f,kr)
for i,f in enumerate(rb[1]):put('rr%d'%i,f,kr)
for i,f in enumerate(rb[2]):put('rh%d'%i,f,kr)
for i,f in enumerate(rb[3]):put('rx%d'%i,f,kr)
# 인장 (아이콘 24 세계)
se=grid(L('castle/seals.png'),[4,4,4,4])
for r,n in [(0,'su'),(1,'sl'),(3,'ss')]:
    for i,f in enumerate(se[r]):put('%s%d'%(n,i),f,24/max(f.size),'c')
# 묶기 (선반)
K=sorted(items,key=lambda k:-items[k][0].height);W=2048;x=y=rh=0;pos={}
for k in K:
    im=items[k][0]
    if x+im.width>W:x=0;y+=rh+2;rh=0
    pos[k]=(x,y);x+=im.width+2;rh=max(rh,im.height)
Ht=y+rh;sheet=Image.new('RGBA',(W,Ht),(0,0,0,0))
Q={}
for k,(px,py) in pos.items():
    im,ax,ay=items[k];sheet.paste(im,(px,py));Q[k]=[px,py,im.width,im.height,round(ax,1),round(ay,1)]
sheet.save(OUT+'/sg36.webp','WEBP',quality=90,method=6)
# 바닥 (세계 1 = 1.5px): 안뜰 6, 왕좌 6 = 96px (64 세계), 길 4·뼈·그을음 = 144px
gr=Image.open(A+'castle/ground.png').convert('RGBA');GW,GH=gr.size;cells=[]
cw=(GW+21)/6;ch=(GH+21)/4
def cell(r,c,inset=8):
    x0=int(c*cw)+inset;y0=int(r*ch)+inset;return gr.crop((x0,y0,int(x0+cw-21-2*inset),int(y0+ch-21-2*inset)))
T={}
def tile(k,im,px,dk=1.0,soft=False):
    im=im.resize((px,px),Image.LANCZOS)
    if dk!=1.0:im=tint(im,dk)
    if soft:
        m=Image.new('L',(px,px),0);yy,xx=np.mgrid[0:px,0:px];d=np.hypot(xx-px/2,yy-px/2)/(px/2);a=np.clip((1-d)/.35,0,1);im.putalpha(Image.fromarray((a*255).astype(np.uint8)))
    T[k]=im
cy=[cell(2,c) for c in range(6)];mean=np.mean([np.asarray(t)[...,:3].mean() for t in cy])
for c,t in enumerate(cy):
    b=np.asarray(t)[...,:3].mean();tile('cy%d'%c,t,96,.62*mean/b)
for c in range(6):tile('tr%d'%c,cell(3,c,4),96)
for c in range(4):tile('rd%d'%c,cell(1,c),144,.9)
tile('bones',cell(1,4),144,1,True);tile('scorch',cell(1,5),144,1,True)
fs=Image.open(A+'castle/field_seamless.png').convert('RGBA')
GQ={};gs=Image.new('RGBA',(576+4+96*6,576),(0,0,0,0));gs.paste(fs,(0,0));GQ['field']=[0,0,576,576]
x=580;y=0
for k in ['cy0','cy1','cy2','cy3','cy4','cy5','tr0','tr1','tr2','tr3','tr4','tr5']:
    if x+96>gs.width:x=580;y+=98
    gs.paste(T[k],(x,y));GQ[k]=[x,y,96,96];x+=98
x=580;y+=98
for k in ['rd0','rd1','rd2','bones','scorch','rd3']:
    if x+144>gs.width:x=580;y+=146
    gs.paste(T[k],(x,y),T[k]);GQ[k]=[x,y,144,144];x+=146
gs=gs.crop((0,0,gs.width,max(576,y+146)))
gs.save(OUT+'/cg36.webp','WEBP',quality=92,method=6)
json.dump({'Q':Q,'G':GQ},open(H+'/q36.json','w'))
print('sg36',sheet.size,os.path.getsize(OUT+'/sg36.webp')//1024,'KB','items',len(Q),'| cg36',gs.size,os.path.getsize(OUT+'/cg36.webp')//1024,'KB')
# ---- 보스 (문지기·묶인 왕): 6열 8줄, 원본이 작으면 키우지 않고 그릴 때 배율(7번째 값)
def cells(p):
    """시트 전체에서 덩어리를 찾아, 무게중심이 든 칸에 붙임: 칸 경계를 넘는 칼끝·사슬도 잘리지 않고, 윗줄에서 내려온 조각은 윗줄 몫"""
    from scipy import ndimage as nd
    im=L(p);W,Hh=im.size;cw,ch=W//6,Hh//8;A=np.asarray(im);a=A[...,3]>20
    lab,n=nd.label(a);sl=nd.find_objects(lab)
    for i in range(n):  # 이웃 칸과 붙어 버린 덩어리는 칸 경계에서 나눔
        ys,xs=sl[i]
        if xs.stop-xs.start>1.3*cw or ys.stop-ys.start>1.3*ch:
            sub=lab[ys,xs];m=sub==i+1;cx=(np.arange(xs.start,xs.stop)//cw)[None,:]+0*m;cy=(np.arange(ys.start,ys.stop)//ch)[:,None]+0*m;key=cy*6+cx
            for kk in np.unique(key[m])[1:]:n+=1;sub[m&(key==kk)]=n
    sz=nd.sum(a,lab,range(1,n+1));cm=nd.center_of_mass(a,lab,range(1,n+1));sl=nd.find_objects(lab)
    own={}
    for i in range(n):
        if sz[i]<30:continue
        r,c=int(cm[i][0]//ch),int(cm[i][1]//cw)
        own.setdefault((min(7,r),min(5,c)),[]).append(i)
    out=[]
    for r in range(8):
        row=[]
        for c in range(6):
            L_=own.get((r,c),[])
            if L_:
                mx=max(sz[i] for i in L_);bi=max(L_,key=lambda i:sz[i]);by,bx=sl[bi];g=ch*.2
                L_=[i for i in L_ if sz[i]>=max(30,0.004*mx) and (sz[i]>=.05*mx or (sl[i][1].start<bx.stop+g and sl[i][1].stop>bx.start-g and sl[i][0].start<by.stop+g and sl[i][0].stop>by.start-g))]
            if not L_:row.append(None);continue
            y0=min(sl[i][0].start for i in L_);y1=max(sl[i][0].stop for i in L_);x0=min(sl[i][1].start for i in L_);x1=max(sl[i][1].stop for i in L_)
            m=np.isin(lab[y0:y1,x0:x1],[i+1 for i in L_]);b=A[y0:y1,x0:x1].copy();b[~m]=0
            row.append((Image.fromarray(b,'RGBA'),c*cw+cw/2-x0,(r+1)*ch-6-y0))
        out.append(row)
    return out
B={}
def putb(k,cel,wh,ref):  # ref = 서 있는 높이(원본 px), wh = 세계 높이
    if not cel:return
    im,ax,ay=cel;s=3*wh/ref;ds=min(1,s);im2=down(im,ds) if ds<1 else im
    B[k]=(im2,ax*ds,ay*ds,round(s/ds,4))
hgt=lambda cel:cel[0].height
gk=cells('castle/gatekeeper.png');ref=np.median([hgt(g) for g in gk[0][:4]])
for r,(nm,n) in enumerate([('id',6),('wk',6),('sl',6),('sw',6),('th',6),('wn',6),('fz',6),('dt',6)]):
    for i in range(n):putb('gk_%s%d'%(nm,i),gk[r][i],52,ref)
bk=cells('castle/bound_king.png');ref=np.median([hgt(g) for g in bk[2][:4]])
for r,(nm,n) in enumerate([('st',6),('br',6),('id',6),('wk',6),('sl',6),('sb',6),('dt',6),('ch',6)]):
    for i in range(n):putb('bk_%s%d'%(nm,i),bk[r][i],42,ref)
# 왕실 철퇴기사 (금빛 문지기 그림, 플레이어 1.4배 = 세계 62): 대기·걷기·내려찍기·사슬 휘두르기·죽음. 붉은 망토는 조금 눅여 경고색과 안 헷갈리게
def tone(cel):
    if not cel:return cel
    im,ax,ay=cel;a=np.asarray(im).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];m=(r>g*1.45)&(r>b*1.35)&(r>60)
    gr=(r+g+b)/3;k=.42;a[...,0]=np.where(m,r*(1-k)+gr*k,r)*np.where(m,.86,1);a[...,1]=np.where(m,g*(1-k)+gr*k,g);a[...,2]=np.where(m,b*(1-k)+gr*k*1.05,b)
    return (Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'),ax,ay)
rk=cells('castle/gatekeeper_gold.png');ref=np.median([hgt(g) for g in rk[0][:4] if g])
for r,nm in [(0,'id'),(1,'wk'),(2,'sl'),(3,'sw'),(7,'dt')]:
    for i in range(6):putb('rk_%s%d'%(nm,i),tone(rk[r][i]),30,ref)
K=sorted(B,key=lambda k:-B[k][0].height);W=2048;x=y=rh=0;pos={}
for k in K:
    im=B[k][0]
    if x+im.width>W:x=0;y+=rh+2;rh=0
    pos[k]=(x,y);x+=im.width+2;rh=max(rh,im.height)
bs=Image.new('RGBA',(W,y+rh),(0,0,0,0));QB={}
for k,(px,py) in pos.items():
    im,ax,ay,sc=B[k];bs.paste(im,(px,py));QB[k]=[px,py,im.width,im.height,round(ax,1),round(ay,1),sc]
bs.save(OUT+'/bs36.webp','WEBP',quality=90,method=6)
J=json.load(open(H+'/q36.json'));J['B']=QB;json.dump(J,open(H+'/q36.json','w'))
print('bs36',bs.size,os.path.getsize(OUT+'/bs36.webp')//1024,'KB',len(QB))
