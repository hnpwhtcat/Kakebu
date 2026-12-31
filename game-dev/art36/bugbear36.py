# 버그베어 진화 그림 (HAN 2026-12-31): bugbear2 = Lv3~4, bugbear3 = Lv5. 6x6 (idle/walk/slam/swing/hit4+roar2/death)
# 칸 간격이 고르지 않아 덩어리(연결 요소)를 격자 칸 중심으로 묶어서 자름. 반투명 얼룩은 본체 주변만 남김.
import sys,json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
SRC='/mnt/project-files/art/summon/'
def cells(fn):
    im=Image.open(SRC+fn).convert('RGBA');A=np.asarray(im).copy();a=A[...,3]
    H,W=a.shape;cw,ch=W/6,H/6
    lab,n=nd.label(a>40);objs=nd.find_objects(lab);cnt=nd.sum(np.ones_like(a),lab,range(1,n+1))
    com=nd.center_of_mass(a>40,lab,range(1,n+1))
    owner=np.zeros(n+1,int)-1
    for i in range(n):
        if cnt[i]<6:continue
        cy,cx=com[i];owner[i+1]=int(min(5,cy//ch))*6+int(min(5,cx//cw))
    out={}
    for c in range(36):
        ids=[i for i in range(1,n+1) if owner[i]==c]
        if not ids:continue
        m=np.isin(lab,ids);m=nd.binary_dilation(m,iterations=2)
        ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        sub=A[y0:y1,x0:x1].copy();sub[...,3]=np.where(m[y0:y1,x0:x1],sub[...,3],0)
        sub[sub[...,3]<12]=0
        out[c]=Image.fromarray(sub)
    return out
def anchor(img):
    a=np.asarray(img).astype(int);al=a[...,3];r,g,b=a[...,0],a[...,1],a[...,2]
    skin=(al>150)&(r>150)&(r>g+25)&(b>g*.78)
    ys,xs=np.where(al>100);bot=ys.max()
    sy,sx=np.where(skin)
    ax=float(np.median(sx)) if len(sx)>200 else float(xs.mean())
    return ax,float(bot+1)
if __name__=='__main__':
    for fn in ['bugbear2.png','bugbear3.png']:
        C=cells(fn);print(fn,len(C),[ (k,v.size) for k,v in sorted(C.items())][:8])

def feet(img,dead=False):
    a=np.asarray(img).astype(int);al=a[...,3];r,g,b=a[...,0],a[...,1],a[...,2]
    skin=(al>150)&(r>110)&(r>g+20)&(b>g*.8)
    ys,xs=np.where(al>100);top,bot=ys.min(),ys.max()+1
    if dead:
        sy,sx=np.where(skin);return float(np.median(sx)),float(bot)
    band=skin.copy();band[:int(bot-(bot-top)*.2)]=False
    sy,sx=np.where(band)
    if len(sx)<30:sy,sx=np.where(skin)
    return float((np.percentile(sx,10)+np.percentile(sx,90))/2),float(bot)
ROWS=['idle','walk','atk','atk2','hitroar','death']
def build():
    b2=cells('bugbear2.png');b3=cells('bugbear3.png')
    def seq(C,row,idx):return [C[row*6+i] for i in idx]
    F2={'idle':seq(b2,0,range(6)),'walk':seq(b2,1,range(6)),'atk':seq(b2,2,range(6)),'atk2':seq(b2,3,range(6)),'hit':seq(b2,4,range(4)),'roar':seq(b2,4,[4,5]),'death':seq(b2,5,range(6))}
    # Lv5: 망치 두 개인 칸 빼기 (대기 줄 전체, 내리치기 4, 휘두르기 4·5) → 대기는 내리치기 6, 휘두르기 6 으로 숨쉬기
    F3={'idle':[b3[17],b3[17],b3[17],b3[23],b3[23],b3[23]],'walk':seq(b3,1,range(6)),'atk':seq(b3,2,[0,1,2,4,5]),'atk2':seq(b3,3,[0,1,2,5]),'hit':seq(b3,4,range(4)),'roar':seq(b3,4,[4,5]),'death':seq(b3,5,range(6))}
    ref2=np.median([np.asarray(f)[...,3].any(1).sum() for f in F2['idle']]);ref3=np.median([np.asarray(f)[...,3].any(1).sum() for f in F3['idle']])
    # 화면 높이 (월드 px): Lv1 48 · Lv2 51 (기존) · Lv3 54 · Lv4 58 · Lv5 63 (몸통 기준, Lv5 는 뿔 포함) · 보스 83~ 보다 작게
    LV={3:(F2,54/ref2),4:(F2,58/ref2),5:(F3,63/ref3)}
    tiles=[];meta={}
    for lv,(F,wk) in LV.items():
        k=wk*2  # 소스 px = 월드 px x HD(2), 원본보다 크게 만들지 않음
        assert k<=1
        A={}
        for nm,L in F.items():
            out=[]
            for i,f in enumerate(L):
                dead=nm=='death' and i>=3
                ax,ay=feet(f,dead)
                w,h=max(1,round(f.width*k)),max(1,round(f.height*k))
                # 프리멀티플라이 후 축소 → 반투명 가장자리 얼룩 방지
                pa=np.asarray(f).astype(np.float32);al=pa[...,3:]/255;pm=np.concatenate([pa[...,:3]*al,pa[...,3:]],2)
                im=Image.fromarray(pm.clip(0,255).astype(np.uint8),'RGBA').resize((w,h),Image.LANCZOS)
                q=np.asarray(im).astype(np.float32);a2=q[...,3:]
                rgb=np.where(a2>0,q[...,:3]*255/np.maximum(a2,1),0);q=np.concatenate([rgb,a2],2);q[q[...,3]<16]=0
                im=Image.fromarray(q.clip(0,255).astype(np.uint8),'RGBA')
                tiles.append(im);out.append([len(tiles)-1,ax*k,ay*k])
            A[nm]=out
        meta[lv]=A
    # 아틀라스 배치
    W=2048;x=y=rh=0;pos=[]
    for t in tiles:
        if x+t.width>W:x=0;y+=rh+1;rh=0
        pos.append((x,y));x+=t.width+1;rh=max(rh,t.height)
    AT=Image.new('RGBA',(W,y+rh));[AT.paste(t,p) for t,p in zip(tiles,pos)]
    AT.save('../newassets/anim26.webp',quality=90,alpha_quality=100,method=6)
    L2=1.5/1.1/2  # 소스 px → 로직 단위 (drawAnim: 로직 x sc(1.1)/AHD(1.5) = 월드)
    J={}
    for lv,A in meta.items():
        J['bugbear@%d'%lv]={nm:[[pos[i][0],pos[i][1],round(tiles[i].width*L2),round(tiles[i].height*L2),round(ax*L2,1),round(ay*L2,1),23,tiles[i].width,tiles[i].height] for i,ax,ay in L] for nm,L in A.items()}
    json.dump(J,open('bb36.json','w'),separators=(',',':'))
    print('atlas',AT.size,'tiles',len(tiles),{lv:A['idle'][0] for lv,A in meta.items()})
if __name__=='__main__' and len(sys.argv)>1:build()
