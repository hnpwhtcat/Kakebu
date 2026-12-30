from fl5 import *
import pickle,os,hashlib
O='/home/claude/t32/assets/';R=pickle.load(open('dk3.pkl','rb'))
for n in ALL:
    if n[:3]=='sit':continue
    a,ax,ay=D[n];ys,xs=np.nonzero(a[...,3]);x0,y0=xs.min(),ys.min();R.append(('b',n,a[y0:ys.max()+1,x0:xs.max()+1],ax-x0,ay-y0))
out={};WW=2000
for P_ in 'bfcx':
    I=[q for q in R if q[0]==P_];x=y=h=0;pos=[];I.sort(key=lambda q:-q[2].shape[0])
    for q in I:
        H_,W_=q[2].shape[:2]
        if x+W_>WW:x=0;y+=h+1;h=0
        pos.append((x,y));x+=W_+1;h=max(h,H_)
    Z=Image.new('RGBA',(WW,y+h));o=out[P_]={}
    for (p,n,z,ax,ay),(X,Y) in zip(I,pos):Z.paste(Image.fromarray(z.astype('uint8')),(X,Y));o[n]=[X,Y,z.shape[1],z.shape[0],round(float(ax),1),round(float(ay),1)]
    Z.save(O+f'dkw{P_}.webp',lossless=True,quality=100,method=6);print(P_,Z.size,os.path.getsize(O+f'dkw{P_}.webp'),len(I))
tip={}
for p,k in(('atk',6),('atkh',8),('watk',6)):
    for i in range(k):
        a,ax,ay=D[p+str(i)];B=blade2(a);tip[p+str(i)]=[round(float(B[2][0]-ax),1),round(float(B[2][1]-ay),1)]
json.dump({'t':out,'tip':tip},open('dk4.json','w'),separators=(',',':'));print(tip)
