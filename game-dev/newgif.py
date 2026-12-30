from newatk import *
from PIL import ImageFont
import glob
def tone(o):
    r=o[...,:3].astype(float);sp=np.ptp(r,2);l=r.mean(2);w=np.clip((125-l)/35,0,1)*np.clip((48-sp)/16,0,1)*(o[...,3]>0);g=np.array([43/50.8,37.8/42.6,39.1/41.9]);o=o.copy();o[...,:3]=np.clip(r*(1+(g-1)*w[...,None]),0,255);return o
def load(fn,n,s=4.04,wx=1.14):
    a,R=cells(fn,n);foot=max(y+np.nonzero((q[...,3]>120).any(1))[0].max() for q,x,y in R);out=[]
    for q,x,y in R:
        m=q[...,3]>120;xs=np.nonzero(m[int(q.shape[0]*.93):].any(0))[0];out.append((tone(small(q,s,wx)),xs.min()/s*wx,(foot-y)/s))
    return out
if __name__=='__main__':
    ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],20,index=1)
    new=load('dknew2/atk.png',6);raw=load('dknew2/atk.png',6,wx=1.);old=[cur('atk%d'%i) for i in range(6)];k=4;W,H=118,122
    ID=[cur('idle%d'%i) for i in range(8)];f0=ID[0][1];id0=np.array(ID[0][0]);fx=np.nonzero(id0[int(id0.shape[0]*.93):,:,3].any(0))[0].min()
    # 발 폭 맞춤: 대기의 뒷발 자리에
    seq=[('i',0),('i',1),('i',2),('i',3)]+[('a',i) for i in (0,1,1,2,3,3,4,5)];fr=[]
    for kind,t in seq:
        S=Image.new('RGB',(W*3*k,H*k),(136,146,130));d=ImageDraw.Draw(S)
        for c,(nm,L) in enumerate((('지금 게임',None),('새 그림 (그대로)',raw),('새 그림 (덩치 맞춤)',new))):
            if kind=='i' or L is None:
                I,g=(ID if kind=='i' else old)[t];o=np.array(I);lx=g[4]-(f0[4]-fx);ly=g[5]-1
            else:o,lx,ly=L[t]
            I=Image.fromarray(o).resize((o.shape[1]*k,o.shape[0]*k),0);S.paste(I,(int(round((c*W+36-lx)*k)),int(round((H-6-ly)*k))),I);d.text((c*W*k+W*k//2,18),nm,fill=(25,25,25),font=ft,anchor='mm')
        fr.append(S)
    P=[x.quantize(150,dither=0) for x in fr];P[0].save('dk-newattack.gif',save_all=True,append_images=P[1:],duration=[150]*4+[95]*8,loop=0)
    T=Image.new('RGB',(W*k*3,H*k*2));T.paste(fr[0],(0,0));T.paste(fr[4],(0,H*k));T.save('/tmp/ng.png')
