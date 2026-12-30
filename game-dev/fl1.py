import pickle
from gear2 import *
from gp1 import *
from gear2 import SWD,scaled,part,paste
import gear2
D=pickle.load(open('dkbase.pkl','rb'))
def sheet(p,mode):
    a=np.array(Image.open('/mnt/user-data/uploads/'+p).convert('RGBA')).astype(float);H,W=a.shape[:2];al=a[...,3]/255;mx=a[...,:3].max(2)
    # 외곽선은 지우고 끝으로 갈수록 옅게
    if mode=='c':
        k=np.clip((mx-120)/110,0,1);a[...,:3]=a[...,:3]*.82+np.array([232,244,255.])*.18
    else:
        k=np.clip((mx-62)/75,0,1);a[...,:3]=np.clip(a[...,:3]*1.22+10,0,255)
    a[...,3]=al*k*255;R=[]
    for r in range(3):
        L=[]
        for c in range(6):
            z=a[r*H//3:(r+1)*H//3,c*W//6:(c+1)*W//6].copy();L.append(z)
        m=np.max([z[...,3] for z in L],0)>60;ys,xs=np.nonzero(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;R.append([z[y0:y1,x0:x1] for z in L])
    return R
FS={'c':sheet('5a5f0016-image.png','c'),'x':sheet('0eab72c0-image.png','x')}
def shrink(z,h=None,w=None,ang=0,flip=False):
    q=z.copy();q[...,:3]*=q[...,3:]/255
    s=(h/z.shape[0]) if h else w/z.shape[1]
    if flip:q=q[:,::-1]
    W_,H_=max(2,round(z.shape[1]*s)),max(2,round(z.shape[0]*s))
    ch=[Image.fromarray(q[...,k].astype(np.float32),'F').resize((W_,H_),Image.BOX) for k in range(4)]
    if ang:ch=[c.rotate(-math.degrees(ang),expand=True,resample=Image.BILINEAR) for c in ch]
    o=np.stack([np.array(c) for c in ch],2);A=o[...,3:];o[...,:3]=np.where(A>1,o[...,:3]*255/np.maximum(A,1),0);o[...,3]=np.where(o[...,3]<34,0,o[...,3]);return Image.fromarray(o.clip(0,255).astype('uint8')),W_,H_
def put(o,im,x,y):paste(o,im,0,x,y)
