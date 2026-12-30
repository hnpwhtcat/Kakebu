import json,sys
from dksheet import g,F
from PIL import Image,ImageDraw
def fr(p,n):
    D={x[0]:x[1:] for x in F[p]};f=D[n];src=f[6] if len(f)>6 and f[6] else 'k1';return g(src).crop((f[0],f[1],f[0]+f[2],f[1]+f[3])),f,src
if __name__=='__main__':
    L=sys.argv[2:];k=int(sys.argv[1]);S=Image.new('RGB',(560*4,(470)*((len(L)+3)//4)),(150,158,142));d=ImageDraw.Draw(S)
    for i,t in enumerate(L):
        p,n=t.split(':');im,f,_=fr(p,n);im=im.resize((im.width*k,im.height*k),0);x=i%4*560;y=i//4*470;S.paste(im,(x+30,y+20),im)
        for q in range(0,f[2],10):d.line((x+30+q*k,y+10,x+30+q*k,y+18),fill=(255,0,0));d.text((x+30+q*k,y),str(q),fill=(0,0,0))
        for q in range(0,f[3],10):d.line((x+20,y+20+q*k,x+28,y+20+q*k),fill=(255,0,0));d.text((x+4,y+16+q*k),str(q),fill=(0,0,0))
        d.text((x+250,y+2),t,fill=(200,0,0))
    S.save('/tmp/tz.png')
