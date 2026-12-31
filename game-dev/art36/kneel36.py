# 무릎 꿇는 데스나이트 (HAN 그림 + 코디네이터가 붙인 판) → newassets/kn36.webp, art36/kn36.json
# 줄 4개: b(빨강) f(주황) c(얼음) x(보라) · 칼과 눈 색만 바꿈 · 기준점: 1~2칸 발, 3칸부터 칼끝
import numpy as np,json,colorsys
from PIL import Image
D='/mnt/project-files/v1236/kneel/';N=['1','2','3','4','6','5','b1','b4','b5','b6']
F=[np.array(Image.open(D+n+'.png').convert('RGBA')) for n in N]
def red(a):r,g,b=[a[...,i].astype(int) for i in range(3)];return (a[...,3]>0)&(r>g+50)&(r>b+40)
def tip(a):
    m=red(a);ys,xs=np.where(m);y=ys.max();return float(xs[ys>=y-1].mean()),float(y+1)
def rfoot(a):
    A=a[...,3]>60;ys=np.where(A.any(1))[0];yb=ys.max();rows=A[yb-3:yb+1].any(0);xs=np.where(rows)[0];
    # 왼쪽(뒷발) 덩어리
    x0=xs.min();x1=x0
    while x1+1<len(rows) and rows[x1+1]:x1+=1
    return (x0+x1)/2,float(yb+1)
def feet(a):
    A=a[...,3]>60;ys=np.where(A.any(1))[0];yb=ys.max();xs=np.where(A[yb-3:yb+1].any(0))[0];return (xs.min()+xs.max())/2,float(yb+1)
a1=feet(F[0]);r1=rfoot(F[0]);O=(a1[0]-r1[0],a1[1]-r1[1])
r2=rfoot(F[1]);A=[a1,(r2[0]+O[0],r2[1]+O[1])]
r3=rfoot(F[2]);a3=(r3[0]+O[0],r3[1]+O[1]);t3=tip(F[2]);V=(a3[0]-t3[0],a3[1]-t3[1])
for k in range(2,10):t=tip(F[k]);A.append((t[0]+V[0],t[1]+V[1]))
HUE={'f':(0.065,1.0,1.0),'c':(0.57,.55,1.05),'x':(0.77,.85,1.0)}
def recol(a,p):
    if p=='b':return a
    b=a.copy();m=red(a);px=a[m][:,:3]/255.;h,s,v=HUE[p];out=[]
    for r,g,bb in px:
        _,S,Vv=colorsys.rgb_to_hsv(r,g,bb);out.append(colorsys.hsv_to_rgb(h,min(1,S*s),min(1,Vv*v)))
    b[m,:3]=(np.array(out)*255).clip(0,255).astype(np.uint8);return b
W=max(f.shape[1] for f in F)+2;H=max(f.shape[0] for f in F)+2
S=Image.new('RGBA',(W*10,H*4));J={}
for r,p in enumerate('bfcx'):
    J[p]=[]
    for k,f in enumerate(F):
        S.paste(Image.fromarray(recol(f,p)),(k*W,r*H));J[p].append([k*W,r*H,f.shape[1],f.shape[0],round(A[k][0],1),round(A[k][1],1)])
S.save('/home/user/kakebu/game-dev/newassets/kn36.webp',lossless=True);json.dump(J,open('/home/user/kakebu/game-dev/art36/kn36.json','w'))
print(S.size,J['b'])
