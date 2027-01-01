# 토게피·펫 효과 (HAN이 본 v1237/src/pet_fx_test.py 와 같은 칸·크기) -> newassets/pf37.webp + art37/pf37.json
# 크기는 시험 GIF 픽셀 기준 (게임 단위의 2배). 아틀라스는 그 2배로 저장하고 게임에서 1/4로 그린다. 줄이기만 함
import json,numpy as np
from PIL import Image
A=np.array(Image.open('/mnt/project-files/art/pet_fx.png').convert('RGBA'));A[A[...,3]<40]=0
def down(f,k):
    b=np.array(f).astype(float);b[...,:3]*=b[...,3:]/255;w,h=max(1,round(f.width*k)),max(1,round(f.height*k))
    c=np.stack([np.array(Image.fromarray(b[...,i].astype('float32')).resize((w,h),Image.BOX)) for i in range(4)],-1)
    al=c[...,3:];r=np.where(al>0,c[...,:3]/np.maximum(al/255,1e-3),0)
    return Image.fromarray(np.concatenate([r.clip(0,255),np.where(al>90,255,0)],-1).astype('uint8'))
X=[0,341,683,1024,1365,1707,2048];ST=2
T=[('star',down(Image.fromarray(A[63:145,222:300]),.17*ST))]
for nm,r,k in (('bl',1,.36),('sl',3,.2),('hs',4,.42),('jk',5,.42)):
    for i in range(6):
        if nm=='hs' and i>2:continue
        T.append((nm+str(i),down(Image.fromarray(A[X[r]:X[r+1],X[i]:X[i+1]]),k*ST)))
W=1024;x=y=sh=0;out={}
pos=[]
for n,f in T:
    if x+f.width>W:x=0;y+=sh+2;sh=0
    pos.append((x,y));x+=f.width+2;sh=max(sh,f.height)
atl=Image.new('RGBA',(W,y+sh))
for (n,f),(px,py) in zip(T,pos):atl.alpha_composite(f,(px,py));out[n]=[px,py,f.width,f.height]
atl.save('/home/user/kakebu/game-dev/newassets/pf37.webp',quality=92,method=6);json.dump(out,open('/home/user/kakebu/game-dev/art37/pf37.json','w'),separators=(',',':'))
print(atl.size,out['star'],out['hs0'],out['bl0'])
