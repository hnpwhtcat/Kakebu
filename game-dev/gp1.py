import pickle,numpy as np
from PIL import Image,ImageDraw
fr=pickle.load(open('/tmp/gp.pkl','rb'))
SP={'idle0':([(27,41),(38,41),(38,68),(27,68)],(33,39.5),0,16),'idle4':([(28,41),(38,41),(39,72),(28,72)],(33.8,40.5),0,17),'cast3':([(35,43),(46,43),(47,71),(35,71)],(41.3,41.5),0,15.5),
'A1':([(30,73),(41,73),(41,100),(30,100)],(36,71),0,16),'A3':([(29,36),(40,36),(40,62),(29,62)],(34.7,35),0,16),'A4':([(32,35),(42,35),(43,46),(38,62),(24,62)],(37.2,35),9,16)}
EX={'cast3':[(24,42),(31,42),(30,67),(23,67)]}
def poly(sh,p):I=Image.new('L',(sh[1],sh[0]));ImageDraw.Draw(I).polygon(p,fill=1);return np.array(I)>0
def red(a):r,g,b=[a[...,i].astype(int) for i in range(3)];return (a[...,3]>0)&((r>g*1.32+6)&(r>b*1.12+4)&(r>42))
def lum(a):return a[...,:3].astype(int).mean(2)
def boneish(a):r,b=a[...,0].astype(int),a[...,2].astype(int);return (lum(a)>84)&(r-b>14)
def plate(a,free,T,ang,L,w0=5.6,w1=3.1,K=6):
    """위는 넓고 아래로 갈수록 좁아지는, 끝이 뭉툭한 쇠판. 6배로 그려서 줄인다"""
    h,w=a.shape[:2];yy,xx=np.mgrid[:h*K,:w*K]/K+.5/K;t=np.deg2rad(ang);dx,dy=xx-T[0],yy-T[1];v=(dx*-np.sin(t)+dy*np.cos(t))/L;s=dx*np.cos(t)+dy*np.sin(t)
    hw=np.where(v<.12,w0-.5+v*4,w0+(w1-w0)*((v-.12)/.88)**.9);u=s/hw;cor=np.where(v>.93,1-((v-.93)/.07)**2*.28,1);ins=(v>=0)&(v<=1)&(np.abs(u)<=cor)
    C=np.zeros((h*K,w*K,3));base=np.array([46,45,50.]);C[:]=base
    C[u<-.1]=[64,63,70];C[u>.12]=[34,33,38];C[np.abs(u+.02)<.13]=[112,111,120]         # 가운데 능선
    C[(u<-.45)&(v<.45)]=[78,77,85]
    for q in (.36,.68):                                                                # 겹친 쇠판 이음매
        C[np.abs(v-q)<.030]=[14,14,17];m=(v>q+.03)&(v<q+.085);C[m]=C[m]*.6+np.array([96,95,104])*.4
    e=(np.abs(u)>cor-1.0/np.maximum(hw,1))|(v>1-1.0/L);C[e]=[15,15,18];m=(v>1-2.1/L)&(v<=1-1.0/L)&(np.abs(u)<cor-1/np.maximum(hw,1));C[m]=[88,87,95]
    m=(np.abs(np.abs(u)-.55)<.14)&(np.abs(v-.2)<.035);C[m]=[120,118,126]
    C*=np.clip(1.06-.22*v,0,2)[...,None]
    A=ins.astype(float).reshape(h,K,w,K).mean((1,3));R=(C*ins[...,None]).reshape(h,K,w,K,3).mean((1,3))/np.maximum(A,1e-6)[...,None]
    m=(A>.5)&free;a=a.copy();a[m,:3]=R[m].clip(0,255);a[m,3]=255;return a
def do(n):
    a=fr[n].copy();p,T,ang,L=SP[n];rd=red(a);bn=boneish(a);R=poly(a.shape[:2],p)
    if n in EX:R|=poly(a.shape[:2],EX[n])
    rm=R&(a[...,3]>0)&~rd&~bn;b=a.copy();b[rm]=0
    # 칼 아래 남은 천 부스러기
    from scipy import ndimage as N
    lb,k=N.label(b[...,3]>0,np.ones((3,3)));sz=np.bincount(lb.ravel());
    for i in range(1,k+1):
        if sz[i]<14:b[lb==i]=0
    yy=np.arange(a.shape[0])[:,None];free=(b[...,3]==0)|(R&~rd&~bn)
    return plate(b,free,T,ang,L)
if __name__=='__main__':
    k=6;S=Image.new('RGB',(6*430,2*470),(150,158,142));d=ImageDraw.Draw(S)
    for i,n in enumerate(SP):
        for r,o in enumerate((fr[n],do(n))):
            I=Image.fromarray(o);I=I.crop((max(0,I.width//2-36),max(0,I.height-76),I.width//2+36,I.height)).resize((min(I.width-max(0,I.width//2-36),72)*k,min(76,I.height)*k),0);S.paste(I,(i*430,r*470+468-I.height),I);d.text((i*430+6,r*470+4),('now ' if r==0 else 'plate ')+n,fill=(200,0,0))
    S.save('groin-plate-test.png')
