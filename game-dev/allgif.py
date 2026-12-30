import json
from PIL import Image,ImageDraw,ImageFont
import glob
T=json.load(open('dk4.json'))['t'];A={k:Image.open(f'/home/claude/t32/assets/dkw{k}.webp').convert('RGBA') for k in 'bfcx'}
ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],17,index=1);R=lambda p,n:[p+str(i) for i in range(n)]
MO=[('대시',(['idle0']*4+R('dash',4))*2),('강공격',R('atkh',8)+['atkh7']*2+R('idle',6)),('시전',R('cast',8)*2),('포효',(R('roar',6)+['idle0','idle1'])*2),('도약',R('jp',10)+R('idle',6)),('쓰러짐·부활',R('death',6)+['death5']*2+['revive0']*2+R('revive',6))]
k=2;W,H=200,232;fr=[]
for t in range(16):
    S=Image.new('RGB',(W*3,H*2*3),(74,80,56));d=ImageDraw.Draw(S)
    for r,q in enumerate('fcx'):
        for c,(n,L) in enumerate(MO):
            f=T[q][L[t]];im=A[q].crop((f[0],f[1],f[0]+f[2],f[1]+f[3])).resize((f[2]*k,f[3]*k),0);C=Image.new('RGBA',(W,H));C.paste(im,(int(84-f[4]*k),int(H-14-f[5]*k)));x,y=c%3*W,(r*2+c//3)*H;S.paste(C,(x,y),C);d.text((x+6,y+3),{'f':'파괴','c':'지배','x':'저주'}[q]+' · '+n,fill=(235,235,235),font=ft)
    fr.append(S)
P=[f.quantize(200,dither=0) for f in fr];P[0].save('dk-allmoves.gif',save_all=True,append_images=P[1:],duration=120,loop=0);fr[2].save('/tmp/am.png')
