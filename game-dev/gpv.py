from gpall import *
import sys
def view(ns,out,k=6,cols=7,W=62,H=50,fnc=get):
    S=Image.new('RGB',(cols*(W*k+26),((len(ns)+cols-1)//cols)*(H*k+30)),(150,158,142));d=ImageDraw.Draw(S)
    for i,n in enumerate(ns):
        a,f=fnc(n);c,b=int(f[4]),int(f[5]);x0=max(0,c-W//2);y0=max(0,b-H+3);C=Image.new('RGBA',(W,H));C.paste(Image.fromarray(a),(-x0,-y0));C=C.resize((W*k,H*k),0);x=i%cols*(W*k+26)+24;y=i//cols*(H*k+30)+26;S.paste(C,(x,y),C);d.text((x+90,y-26),n,fill=(180,0,0))
        for q in range(x0,x0+W):
            if q%10==0:d.line((x+(q-x0)*k,y-6,x+(q-x0)*k,y+H*k),fill=(170,120,110));d.text((x+(q-x0)*k,y-16),str(q),fill=0)
        for q in range(y0,y0+H):
            if q%10==0:d.line((x-4,y+(q-y0)*k,x+W*k,y+(q-y0)*k),fill=(170,120,110));d.text((x-22,y+(q-y0)*k-5),str(q),fill=0)
        S.paste(C,(x,y),C)
    S.save(out)
if __name__=="__main__":view(['walk%d'%i for i in range(8)]+['dash%d'%i for i in range(4)]+['hurt%d'%i for i in range(4)]+['roar0','death1','death2','revive3','pose3'],'/tmp/v1.png')
if __name__=="__main__":view(['lnA%d'%i for i in range(3)]+['lnB%d'%i for i in range(5)]+['spin%d'%i for i in range(8)]+['revive2','death3','revive1','death4','revive0'],'/tmp/v2.png')
if __name__=="__main__":view(['sp%d'%i for i in range(9)]+['jp%d'%i for i in range(2,9)]+['fl%d'%i for i in (3,5,7,8,11,13)],'/tmp/v3.png')
