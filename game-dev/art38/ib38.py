# 서리 폭발: art/mobs_ice/ice_fx.png 4번째 줄 (6칸: 금 간 원판 → 얼음 솟음 → 안개) -> newassets/ib38.webp + art38/ib38.json
# 줄이기만 함 (K=.6). json: f=[[x,y,w,h,ax,ay]...] (ax,ay=칸 중심에서 그림 왼쪽 위까지), W=가장 넓은 칸 폭
import json,numpy as np
from PIL import Image
A=np.array(Image.open('/mnt/project-files/art/mobs_ice/ice_fx.png').convert('RGBA'));al=A[...,3]>24
def segs(on,gap,mn):
    out=[];i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j:j+gap].any():j+=1
            if j-i>=mn:out.append((i,j))
            i=j
        i+=1
    return out
R=segs(al.sum(1)>2,12,20);print('rows',R)
y0,y1=R[3];band=al[y0:y1]
C=segs(band.sum(0)>0,14,30);print('cols',C)
assert len(C)==6,C
K=.6;fr=[];ims=[]
for (a,b) in C:
    ys=np.where(band[:,a:b].any(1))[0];t,u=y0+ys[0],y0+ys[-1]+1
    im=Image.fromarray(A[t:u,a:b]);w,h=max(1,round(im.width*K)),max(1,round(im.height*K))
    im=im.resize((w,h),Image.LANCZOS);cx=(a+b)/2;cy=(y0+y1)/2
    ims.append(im);fr.append([0,0,w,h,round((a-cx)*K,1),round((t-cy)*K,1)])
W=sum(i.width for i in ims)+2*len(ims);H=max(i.height for i in ims)
atl=Image.new('RGBA',(W,H));x=0
for i,f in zip(ims,fr):atl.alpha_composite(i,(x,0));f[0]=x;x+=i.width+2
atl.save('/home/user/kakebu/game-dev/newassets/ib38.webp',quality=90,method=6)
json.dump({'f':fr,'W':max(f[2] for f in fr)},open('/home/user/kakebu/game-dev/art38/ib38.json','w'),separators=(',',':'))
print(atl.size,[f[2:4] for f in fr])
