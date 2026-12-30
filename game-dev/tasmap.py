import numpy as np
from tas import *
T="""idle0 38 21.6|idle1 37.3 21.8|idle2 37.3 21|idle3 36.7 21.6|idle4 39.3 22.8|idle5 36.7 21.6|idle6 37.3 21|idle7 37.3 21.8
cast0 48 28.8|cast1 46.3 26.8|cast2 46.3 27.6|cast3 48.3 27.6|cast4 48.8 28.6|cast5 48 28.2|cast6 47.3 26.8|cast7 45.5 28.2
roar1 44.3 26.9|roar2 45.5@62 28.2|roar3 49.3@61 31.1|roar4 41.3 24.5|roar5 45 27.3
guard0 43.3 28.8|guard1 43.5 26.9|guard2 46 28.9|guard3 44.7 27.4|guard4 44.3 27.2|guard5 43.7 26.9
pose0 37 24.8|pose1 36.3 21.8|pose2 34 19.4|pose3 - 15.4|pose4 31 15.4|pose5 30 14.8
death0 38 25|revive4 27.3 13.4|revive5 34 20.2|win0 34.3 19.7|win1 37 23.5|win2 36.3@49 22.3|win3 29 14.8|win4 24.3 11.7|win5 27 13.5
lnA0 40.5@39 21.2|lnA1 42.5 25|lnA2 37.3 21|lnB0 39.4 21.5|lnB1 40.5 23|lnB2 40.2 24.7|lnB3 37.5@42 19.5|lnB4 32.3 18.8
dash0 49.8 -|dash1 51.3 -|dash2 43.5@37 -|dash3 48.2 -|sp9 43 23.5
fl0 35 18.8|fl1 36 22.2|fl2 39 25|fl3 64 -|fl4 63.3@42 -|fl11 38 -|fl12 38 -|fl13 38 -|fl14 37.3 22.3|fl15 37.3 22.2|fl16 34 20.3|fl17 34.3 19.7
jp0 39.3 22.8|jp1 40.4 22.3@43|jp2 42.8 27.8|jp3 47.5 32.3|jp4 49.5 33.5|jp5 56.3 41.2|jp6 36.5 20|jp9 40.3 25.5
th0 40.3 -|th1 45.3 28.1|th2 45.3 28|th3 44.5 26.9|th4 48 29.2|th5 42.3 24.4"""
TB={}
for e in T.replace('\n','|').split('|'):n,r,l=e.split();TB[n]=(r,l)
def comp(a,t):
    if t=='-':return None
    x,_,y=t.partition('@');x=float(x);C=[c for c in legs(a) if abs(c[1][0]-x)<.7 and (not y or abs(c[1][1]-float(y))<=1.5)]
    return C[0] if C else None
def plan(n):
    a=np.array(fr('base',n)[0]);r,l=TB[n];L=[];R=comp(a,r);Q=comp(a,l)
    if r!='-' and not R:print('!R',n)
    if l!='-' and not Q:print('!L',n)
    if Q:
        (x,y),(X,Y)=Q[1:];L.append((PL,(x-(-2.2),y-2.5),float(np.clip(np.degrees(np.arctan2(Y-y,X-x)),105,140)),.92))
    if R:
        (x,y),(X,Y)=R[1:];L.append((PR,(x-2.2,y-2.5),float(np.clip(np.degrees(np.arctan2(Y-y,X-x)),36,74)),.92))
    return a,L
if __name__=='__main__':
    ns=list(TB);k=3;C=10;W=200;H=240;S=Image.new('RGB',(W*C,H*((len(ns)+C-1)//C)),(150,158,142));d=ImageDraw.Draw(S)
    for i,n in enumerate(ns):
        a,L=plan(n);q,p=apply(a,L);f=fr('base',n)[1];I=Image.fromarray(q);c=int(f[4])
        I=I.crop((max(0,c+p-34),max(0,I.height-86),c+p+34,I.height)).resize((68*k,min(86,I.height)*k),0);x=i%C*W;y=i//C*H;S.paste(I,(x-2,y+H-I.height+14),I);d.text((x+4,y+2),n,fill=(200,0,0))
    S.save('/tmp/tas.png');print(S.size)
