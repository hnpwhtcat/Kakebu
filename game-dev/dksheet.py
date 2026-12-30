import json
from PIL import Image,ImageDraw
A='/home/claude/t32/assets/';F=json.load(open('/tmp/dkf.json'));IM={}
def g(n):
    if n not in IM:IM[n]=Image.open(A+n+'.webp').convert('RGBA')
    return IM[n]
import sys
def sheet(p,names,out,k=2,cols=14):
    D={x[0]:x[1:] for x in F[p]};L=[n for n in names if n in D];W=100;H=100;rows=(len(L)+cols-1)//cols
    S=Image.new('RGB',(cols*W*k//1,rows*(H*k+14)),(120,128,112));d=ImageDraw.Draw(S)
    for i,n in enumerate(L):
        f=D[n];src=f[6] if len(f)>6 and f[6] else 'k1';im=g(src).crop((f[0],f[1],f[0]+f[2],f[1]+f[3])).resize((int(f[2]*k),int(f[3]*k)),0)
        x=(i%cols)*W*k;y=(i//cols)*(H*k+14);px=int(x+W*k/2-f[4]*k);py=int(y+H*k+0-f[5]*k-4)
        S.paste(im,(px,py),im);d.text((x+4,y+2),n,fill=(255,255,0))
    S.save(out);print(S.size,len(L))
al=[x[0] for x in F['base']]
if __name__=='__main__':
    p=sys.argv[1]
    sheet(p,[n for n in al if n.rstrip('0123456789') in ('idle','walk','dash','atk','atkh','cast')],'/tmp/dkA.png',cols=10)
    sheet(p,[n for n in al if n.rstrip('0123456789') in ('roar','hurt','guard','pose','watk','win','lnA','lnB')],'/tmp/dkB.png',cols=10)
    sheet(p,[n for n in al if n.rstrip('0123456789') in ('spin','sp','fl','jp','th','revive','death')],'/tmp/dkC.png',cols=10)
