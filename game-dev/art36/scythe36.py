# 사신의 낫 (HAN 그림 art/skill_scythe.png 3줄 6칸) → newassets/sc36.webp + art36/sc36.json, 아이콘은 icons.webp 58번 칸
import numpy as np,json
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('/mnt/project-files/art/skill_scythe.png').convert('RGBA')
R=[(74,440),(550,973),(1065,1449)]
C=[[(54,408),(490,851),(938,1291),(1359,1780),(1838,2199),(2294,2648)],[(25,428),(480,877),(919,1318),(1357,1779),(1812,2207),(2267,2669)],[(73,387),(501,854),(948,1297),(1422,1716),(1834,2199),(2276,2653)]]
def cell(r,c):(y0,y1),(x0,x1)=R[r],C[r][c];return im.crop((x0,y0,x1,y1))
def down(c,s):w,h=max(1,round(c.width*s)),max(1,round(c.height*s));a=np.asarray(c.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA')).copy();a[a[...,3]<8]=0;return Image.fromarray(a)
K=.27  # 세계 1 = 3px
items={'scT':down(cell(0,0),K),'scR':down(cell(1,0),K)}
for i,k in enumerate(['fxS','fxC','fxX','fxP','fxF']):items[k]=down(cell(2,i),K*1.1)
W=sum(v.width+2 for v in items.values());H=max(v.height for v in items.values())
S=Image.new('RGBA',(W,H));J={};x=0
for k,v in items.items():S.paste(v,(x,0));J[k]=[x,0,v.width,v.height];x+=v.width+2
S.save('/home/user/kakebu/game-dev/newassets/sc36.webp',lossless=True);json.dump(J,open('/home/user/kakebu/game-dev/art36/sc36.json','w'));print(S.size,J)
# 아이콘
ic=Image.open('/home/user/kakebu/game/assets/icons.webp').convert('RGBA')
c=cell(2,5);c.thumbnail((44,44),Image.LANCZOS)
t=Image.new('RGBA',(48,48),(0,0,0,0));d=ImageDraw.Draw(t);d.rounded_rectangle((0,0,47,47),6,fill=(22,16,30,255))
gl=Image.new('RGBA',(48,48),(0,0,0,0));ImageDraw.Draw(gl).ellipse((8,8,40,40),fill=(120,60,180,90));gl=gl.filter(ImageFilter.GaussianBlur(6));t.alpha_composite(gl)
t.alpha_composite(c,((48-c.width)//2,(48-c.height)//2))
ic.paste(t,(4*48,6*48));ic.save('/home/user/kakebu/game-dev/newassets/icons.webp',lossless=True);print('icon ok')
