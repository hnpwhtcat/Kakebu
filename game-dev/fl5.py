from wp1 import *
import re as _re
SWF=SWD['f'];W3={'f':SWF,'c':weapon('c',5),'x':weapon('x',5)}
FMj=json.load(open('dkfmap.json'))
for n in FMj:
    if n.startswith('sit'):a,f=getf(n);D[n]=(a,f[4],f[5])
for n in('hurt0','hurt1'):
    a,ax,ay=D[n];a=a.copy();lo=a[-4:];lo[(lo[...,:3].max(2)<42)]=0;D[n]=(a,ax,ay)
ALL=[n for n in D if not n.startswith('spin')]
if __name__=='__main__':
    ft=ImageFont.load_default();cw,ch,cols=112,112,14;s=2
    L=[n for n in ALL if _re.sub(r'\d','',n) not in('idle','walk','atk')];O=Image.new('RGB',(cols*cw*s,-(-len(L)//cols)*ch*s),(136,146,130));d=ImageDraw.Draw(O)
    for i,n in enumerate(L):
        a,ax,ay=D[n];x,y=i%cols*cw*s,i//cols*ch*s;im=Image.fromarray(a);im=im.resize((im.width*s,im.height*s),0);X=x+int((48-ax)*s);Y=y+int((106-ay)*s);O.paste(im,(X,Y),im);d.text((x+2,y),n,fill=(0,0,0))
        S=skull(a);B=blade2(a)
        if S:
            d.ellipse([X+S[0]*s-5,Y+S[1]*s-5,X+S[0]*s+5,Y+S[1]*s+5],outline=(0,0,255),width=2)
            for q in knees(a,n):d.ellipse([X+q[0]*s-4,Y+q[1]*s-4,X+q[0]*s+4,Y+q[1]*s+4],outline=(0,255,0),width=2)
        if B:d.line([X+B[1][0]*s,Y+B[1][1]*s,X+B[2][0]*s,Y+B[2][1]*s],fill=(255,255,0),width=1);d.ellipse([X+B[1][0]*s-3,Y+B[1][1]*s-3,X+B[1][0]*s+3,Y+B[1][1]*s+3],fill=(255,255,0))
        else:d.text((x+60,y),'NO BLADE',fill=(255,0,0))
    O.save('/tmp/mk.png');print(O.size,len(L))
