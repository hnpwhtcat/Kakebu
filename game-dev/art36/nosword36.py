# 수확(v12.36.2): 낫을 휘두르는 동안 데스나이트의 칼을 숨김 → 계열별 cast 프레임에서 칼만 지운 아틀라스 (newassets/dkns.webp + dkns.json)
import re,json,sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
s=open('/home/user/kakebu/game/index.html').read()
i=s.find('const DKW=')+len('const DKW=');D,_=json.JSONDecoder().raw_decode(s[i:])
def blade(p,a):
    r,g,b,al=[a[...,k].astype(int) for k in range(4)];v=np.maximum(np.maximum(r,g),b);mn=np.minimum(np.minimum(r,g),b);sat=(v-mn)
    if p=='b':m=(r>120)&(r>g+60)&(r>b+50)
    elif p=='f':m=(r>140)&(r>b+70)&(g>40)&(sat>70)
    elif p=='c':m=(b>120)&(b>r+20)&(v>110)
    else:m=((b>120)&(r>100)&(b>g+30)&(v>130))|((v>200)&(sat<70)&(b>170))
    return m&(al>20)
NAMES=['cast%d'%k for k in range(8)]
tiles=[];meta={}
IB=np.array(Image.open('/home/user/kakebu/game/assets/dkwb.webp').convert('RGBA'))
for p in 'bfcx':
    im=np.array(Image.open(f'/home/user/kakebu/game/assets/dkw{p}.webp').convert('RGBA'))
    meta[p]={}
    for n in NAMES:
        f=D[p][n];x,y,w,h=f[0],f[1],f[2],f[3];c=im[y:y+h,x:x+w].copy()
        m=blade(p,c);H=c.shape[0]
        if p!='b':  # 몸은 기본(b)과 같다: 기본에서 칼이 아닌 몸이 없는 자리에 있는 것 = 이 계열의 칼
            fb=D['b'][n];cb=IB[fb[1]:fb[1]+fb[3],fb[0]:fb[0]+fb[2]];bb=np.zeros(c.shape[:2],bool);hb=min(cb.shape[0],H)
            body=(cb[...,3]>20)&~blade('b',cb);body=nd.binary_dilation(body,iterations=1)
            ww=min(body.shape[1],bb.shape[1]);bb[H-hb:,:ww]=body[cb.shape[0]-hb:,:ww]
            m=m|((c[...,3]>40)&~bb)
        m[:int(H*.42)]=False  # 머리·어깨 불꽃은 그대로
        lab,nn=nd.label(m);sz=nd.sum(m,lab,range(1,nn+1))
        keep=np.isin(lab,[k+1 for k,v in enumerate(sz) if v>=25])  # 칼날만 (큰 덩어리)
        keep=nd.binary_dilation(keep,iterations=2)&(c[...,3]>0)
        c[keep]=0
        tiles.append(Image.fromarray(c));meta[p][n]=[len(tiles)-1]+list(f[2:6])
W=sum(t.width+2 for t in tiles);H=max(t.height for t in tiles);AT=Image.new('RGBA',(W,H));x=0;J={}
for p in meta:
    J[p]={}
    for n,v in meta[p].items():
        t=tiles[v[0]];AT.paste(t,(x,0));J[p][n]=[x,0]+v[1:];x+=t.width+2
AT.save('/home/user/kakebu/game-dev/newassets/dkwns.webp',lossless=True)
json.dump(J,open('/home/user/kakebu/game-dev/art36/dkns.json','w'),separators=(',',':'))
prev=Image.new('RGBA',(AT.width,AT.height*2),(60,70,60,255))
orig=Image.new('RGBA',AT.size);x=0
for p in meta:
    img=Image.open(f'/home/user/kakebu/game/assets/dkw{p}.webp').convert('RGBA')
    for n in NAMES:
        f=D[p][n];orig.paste(img.crop((f[0],f[1],f[0]+f[2],f[1]+f[3])),(x,0));x+=f[2]+2
prev.alpha_composite(orig,(0,0));prev.alpha_composite(AT,(0,AT.height));prev.save('/tmp/dkns_prev.png');print(AT.size)
