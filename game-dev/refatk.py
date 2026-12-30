import numpy as np
from PIL import Image
from dksheet import F
D={x[0]:x[1:] for x in F['base']};K=Image.open('/home/claude/t32/assets/k1.webp').convert('RGBA')
def c(n):f=[int(v) for v in D[n][:4]];return K.crop((f[0],f[1],f[0]+f[2],f[1]+f[3])),D[n]
def row(ns,k,W,H,out,sil=False):
    S=Image.new('RGBA',(W*len(ns)*k,H*k),(150,158,142,255))
    for i,n in enumerate(ns):
        I,f=c(n)
        if sil:
            a=np.array(I);r=a[...,:3].astype(int);red=(r[...,0]>95)&(r[...,0]>r[...,1]*1.75)&(r[...,0]>r[...,2]*1.6);yy=np.arange(a.shape[0])[:,None]
            sk=(r.mean(2)>120)&(yy<a.shape[0]*.55);a[...,:3]=np.where(red[...,None],[220,40,40],np.array([70,74,84]));I=Image.fromarray(a)
        S.alpha_composite(I.resize((I.width*k,I.height*k),0),(int((i*W+W*.45-f[4])*k),int((H-6-f[5])*k)))
    S.convert('RGB').save(out);print(out,S.size)
row(['idle0','win1'],10,86,92,'ref1-design.png')
row(['atk0','atkh3','atk2','atk3','atkh6','atk5'],4,120,142,'ref2-motion.png',True)
if __name__=='__main__':
    row(['atkh%d'%i for i in range(8)],3,120,142,'ref3-heavy-motion.png',True)
    row(['watk%d'%i for i in range(6)],4,112,120,'ref4-walk-motion.png',True)
