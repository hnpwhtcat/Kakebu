# 공격 예고 새 그림: art/telegraph2.png (6칸 x 3줄: 원·부채꼴·직선) -> newassets/tg39.webp + art39/tg39.json
# 안쪽 채움은 반투명(알파 최대 70/255), 테두리·룬은 그대로, 흐린 잡티 지움. K배로 줄임(키우지 않음)
import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
A=np.array(Image.open('/mnt/project-files/art/telegraph2.png').convert('RGBA')).astype(np.float32)
K=.75
ROWS=[('c',100,320,(127,206.5)),('k',400,650,(20,525)),('l',760,900,(17,824.5))]
out={};frs=[]
for n,y0,y1,(axs,ays) in ROWS:
    # 줄 전체에서 공통 상자
    band=A[y0:y1]
    boxes=[]
    for i in range(6):
        m=band[:,i*256:(i+1)*256,3]>20;ys,xs=np.where(m);boxes.append((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    bx0=min(b[0] for b in boxes)-2;by0=min(b[1] for b in boxes)-2;bx1=max(b[2] for b in boxes)+2;by1=max(b[3] for b in boxes)+2
    bx0=max(0,bx0);by0=max(0,by0);bx1=min(256,bx1);by1=min(y1-y0,by1)
    for i in range(6):
        c=band[by0:by1,i*256+bx0:i*256+bx1].copy();a=c[...,3]
        a[a<20]=0
        m=a>40;inner=nd.binary_erosion(m,iterations=7)
        fill=inner&(c[...,1]<70)
        a[fill]=np.minimum(a[fill],70)
        c[...,3]=a
        im=Image.fromarray(c.astype('uint8'),'RGBA');w,h=max(1,round(im.width*K)),max(1,round(im.height*K))
        im=im.resize((w,h),Image.LANCZOS);frs.append((n+str(i),im,((axs-bx0)*K,(ays-y0-by0)*K)))
W=1024;x=y=sh=0;pos=[]
for n,im,_ in frs:
    if x+im.width>W:x=0;y+=sh+2;sh=0
    pos.append((x,y));x+=im.width+2;sh=max(sh,im.height)
atl=Image.new('RGBA',(W,y+sh))
for (n,im,(ax,ay)),(px,py) in zip(frs,pos):atl.alpha_composite(im,(px,py));out[n]=[px,py,im.width,im.height,round(ax,1),round(ay,1)]
G={'C':{'rx':113*K,'ry':52*K},'K':{'L':212*K,'t':.45},'L':{'L':220*K,'hw':28.5*K,'cap':30*K,'m0':(98-17)*K,'m1':(158-17)*K}}
atl.save('/home/user/kakebu/game-dev/newassets/tg39.webp',quality=90,method=6)
json.dump({'f':out,'g':G},open('/home/user/kakebu/game-dev/art39/tg39.json','w'),separators=(',',':'))
print(atl.size,out['c0'],out['k0'],out['l0'])
