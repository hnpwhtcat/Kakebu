from fl5 import *
import fl5,gear2,pickle,sys
from multiprocessing import Pool
def one(a):
    n,p=a;SWD[p]=W3[p];pr=n.rstrip('0123456789');i=int(n[len(pr):]);ph=i*6//8 if pr in('idle','walk','cast') else i
    o,ax,ay=natural(n,p,ph%6,EYE[p]);z=np.array(o);ys,xs=np.nonzero(z[...,3]);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    # 바닥 아래로 삐져나온 칼 정리
    return p,n,z[y0:y1,x0:x1],float(ax-x0),float(ay-y0)
if __name__=='__main__':
    with Pool(4) as P:R=P.map(one,[(n,p) for p in 'fcx' for n in ALL],chunksize=8)
    pickle.dump(R,open('dk3.pkl','wb'));cw,ch,cols=116,122,14;s=2
    for p in (sys.argv[1] if len(sys.argv)>1 else 'fcx'):
        L=[r for r in R if r[0]==p];O=Image.new('RGB',(cols*cw*s,-(-len(L)//cols)*ch*s),(74,80,56));d=ImageDraw.Draw(O)
        for i,(_,n,z,ax,ay) in enumerate(L):
            x,y=i%cols*cw*s,i//cols*ch*s;im=Image.fromarray(z);im=im.resize((im.width*s,im.height*s),0);O.paste(im,(x+int((48-ax)*s),y+int((114-ay)*s)),im);d.text((x+2,y),n,fill=(255,255,255))
        O.save(f'/tmp/all3_{p}.png')
