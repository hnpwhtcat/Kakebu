# v12.34 받은 시트 -> 투명 프레임. python3 cut.py  (결과: frames/*.png + frames.json)
import numpy as np, json, os
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H); os.makedirs(H+'/frames',exist_ok=True)

def bgmap(a,mask0):
    # 배경색을 자리마다 추정: 물체 둘레를 뺀 곳을 넓게 흐려서 채움
    m=(~nd.binary_dilation(mask0,iterations=25)).astype(float)
    out=np.zeros_like(a)
    for c in range(3):
        num=nd.gaussian_filter(a[...,c]*m,40); den=nd.gaussian_filter(m,40)
        out[...,c]=num/np.maximum(den,1e-4)
    return out

def char_alpha(a):
    g=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
    d0=np.sqrt(((a-g)**2).sum(-1)); bg=bgmap(a,d0>14)
    d=np.sqrt(((a-bg)**2).sum(-1))
    core=d>20
    core=nd.binary_opening(core,iterations=1)
    lab,n=nd.label(core); sz=nd.sum(core,lab,range(1,n+1))
    keep=np.isin(lab,1+np.where(sz>=60)[0])
    keep=nd.binary_fill_holes(keep)
    band=nd.binary_dilation(keep,iterations=2)&~keep
    al=keep.astype(float); al[band]=np.clip((d[band]-6)/16,0,1)
    return al,bg

def glow_alpha(a,uponly=False):
    g=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
    d0=np.abs(a-g).max(-1); bg=bgmap(a,d0>10)
    up=np.clip((a-bg)/np.maximum(255-bg,1),0,1); dn=np.clip((bg-a)/np.maximum(bg,1),0,1)
    al=(up if uponly else np.maximum(up,dn)).max(-1)
    al=np.clip((al-.05)/.95,0,1)
    return al,bg

def unblend(a,al,bg):
    q=np.maximum(al,1e-3)[...,None]
    c=(a-(1-al[...,None])*bg)/q
    return np.clip(c,0,255)

def cells(img,cols,rows,counts,kind,name,clean=None):
    a=np.asarray(Image.open(img).convert('RGB')).astype(float)
    if kind=='mix':
        a1,bg=char_alpha(a);a2,_=glow_alpha(a,True);al=np.maximum(a1,a2)
    else: al,bg=(char_alpha if kind=='char' else glow_alpha)(a)
    if clean: al=clean(al)
    rgb=unblend(a,al,bg)
    h,w=al.shape; cw=w/cols; ch=h/rows; out=[]
    for r,n in enumerate(counts):
        row=[]
        for c in range(n):
            x0,y0=int(c*cw),int(r*ch); x1,y1=int((c+1)*cw),int((r+1)*ch)
            A=al[y0:y1,x0:x1].copy()
            if kind=='char':  # 셀 안의 가장 큰 덩어리 + 가까운 조각만
                m=A>.5;lab,k=nd.label(nd.binary_dilation(m,iterations=6))
                if k>1:
                    sz=nd.sum(m,lab,range(1,k+1));b=1+int(np.argmax(sz));A[lab!=b]=0
            if kind=='mix':
                m=A>.3;lab,k=nd.label(nd.binary_dilation(m,iterations=3))
                if k>1:
                    sz=nd.sum(m,lab,range(1,k+1));b=1+int(np.argmax(sz));L=rgb[y0:y1,x0:x1].mean(-1);B=bg[y0:y1,x0:x1].mean(-1)
                    for j in range(1,k+1):
                        if j==b:continue
                        q=lab==j
                        if (L[q]*A[q]).sum()/max(1e-3,A[q].sum())<B[q].mean()+30:A[q]=0
            ys,xs=np.where(A>.04)
            if not len(ys): row.append(None);continue
            bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
            im=np.dstack([rgb[y0:y1,x0:x1],A*255])[by0:by1,bx0:bx1].astype(np.uint8)
            fn=f'{name}_{r}_{c}.png';Image.fromarray(im,'RGBA').save(H+'/frames/'+fn)
            row.append({'f':fn,'cx':int(x0),'cy':int(y0),'bx':int(bx0),'by':int(by0),'w':int(bx1-bx0),'h':int(by1-by0)})
        out.append(row)
    return out

J={}
J['guard']=cells(W+'/art/guard.jpg',6,6,[4,6,6,2,2,6],'char','guard')
J['robot']=cells(W+'/art/robot.jpg',6,6,[4,6,6,2,2,6],'char','robot')
J['exo']=cells(W+'/art/exo.jpg',4,6,[2,4,4,4,2,4],'mix','exo')
J['holy']=cells(W+'/art/holy.jpg',4,4,[4,4,4,4],'glow','holy')
J['taunt']=cells(W+'/art/taunt.jpg',4,6,[4,4,4,4,4,4],'glow','taunt')
json.dump(J,open(H+'/frames.json','w'))
print('ok')
