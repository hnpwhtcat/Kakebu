# 폭탄 고블린 (HAN 그림 art/bomb_goblin.png, 6x6, 오른쪽 보기) -> newassets/bg40.webp + art40/bg40.json
# 줄: 대기6 · 걷기6 · 던지기6(4칸째 손을 떠남) · 맞음2+쓰러짐4 · 폭탄(1-4 날아감, 5 놓임, 6 터지기 직전) · 폭발6. 알파 40 밑은 지움. 그림은 줄이기만.
import json,numpy as np
from PIL import Image
im=np.array(Image.open('/mnt/project-files/art/bomb_goblin.png').convert('RGBA'));im[im[...,3]<40]=0
CW,CH=1024/6,1536/6;ST=1.4
def cell(r,c):
    a=im[int(r*CH):int((r+1)*CH),int(c*CW):int((c+1)*CW)].copy();ys,xs=np.nonzero(a[...,3]);return a,ys,xs
# 캐릭터 크기: 대기 1칸 높이 -> 51 (그릴 때 34)
a,ys,xs=cell(0,0);K=47/(ys.max()-ys.min()+1)
tiles=[]
def add(name,r,c,k,anc):
    a,ys,xs=cell(r,c)
    if not len(ys):return
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    if anc=='foot':
        mid=a[int(y0+(y1-y0)*.35):int(y0+(y1-y0)*.75),x0:x1,3];xx=np.nonzero(mid)[1];ax=float(np.median(xx)) if len(xx) else (x1-x0)/2
        ay=float(y1-y0)
    else:ax=(x1-x0)/2;ay=(y1-y0)/2
    img=Image.fromarray(a[y0:y1,x0:x1]);s=k*ST;W,H=max(1,round(img.width*s)),max(1,round(img.height*s))
    f=img.resize((W,H),Image.LANCZOS);tiles.append((name,f,ax*s,ay*s))
for i in range(6):add('idle',0,i,K,'foot')
for i in range(6):add('walk',1,i,K,'foot')
for i in range(6):add('atk',2,i,K,'foot')
for i in range(2):add('hit',3,i,K,'foot')
for i in range(2,6):add('death',3,i,K,'foot')
for i in range(6):add('bomb',4,i,K*.6,'mid')
# 폭발: 반경 30 정도를 덮게 (가장 큰 칸 폭 -> 64)
mx=max(cell(5,i)[2].max()-cell(5,i)[2].min()+1 for i in range(1,4));KX=96/mx
for i in range(6):add('boom',5,i,KX,'mid')
W=2048;x=y=sh=0;pos=[]
for n,f,ax,ay in tiles:
    if x+f.width>W:x=0;y+=sh+2;sh=0
    pos.append((x,y));x+=f.width+2;sh=max(sh,f.height)
atl=Image.new('RGBA',(W,y+sh));out={}
for (n,f,ax,ay),(px,py) in zip(tiles,pos):
    atl.alpha_composite(f,(px,py));out.setdefault(n,[]).append([px,py,round(f.width/ST,1),round(f.height/ST,1),round(ax/ST,1),round(ay/ST,1),25,f.width,f.height])
atl.save('/home/user/kakebu/game-dev/newassets/bg40.webp',quality=92,method=6)
json.dump(out,open('/home/user/kakebu/game-dev/art40/bg40.json','w'),separators=(',',':'))
print(atl.size,{k:[(v[2],v[3]) for v in L][:2] for k,L in out.items()})
