import numpy as np, sys, os, json
from PIL import Image
from scipy import ndimage
def rows_of(a, thr=24, gap=6, minh=12):
    m=a>thr
    pr=m.sum(1)
    on=pr>2
    rows=[];y=0;H=len(on)
    while y<H:
        if on[y]:
            y0=y
            while y<H and (on[y] or (y+gap<H and on[y:y+gap].any())): y+=1
            if y-y0>=minh: rows.append((y0,y))
        y+=1
    return rows
def frames_of(a,y0,y1,thr=24,gap=4,minw=6):
    m=a[y0:y1]>thr
    pc=m.sum(0); on=pc>0
    fr=[];x=0;W=len(on)
    while x<W:
        if on[x]:
            x0=x
            while x<W and (on[x] or (x+gap<W and on[x:x+gap].any())): x+=1
            if x-x0>=minw:
                sub=m[:,x0:x]; ys=np.where(sub.any(1))[0]
                fr.append((x0,y0+ys[0],x,y0+ys[-1]+1, int(sub.sum())))
        x+=1
    return fr
if __name__=='__main__':
    for p in sys.argv[1:]:
        a=np.array(Image.open(p).convert('RGBA'))[:,:,3]
        print('##',os.path.basename(p),a.shape)
        for (y0,y1) in rows_of(a):
            fr=frames_of(a,y0,y1)
            big=[f for f in fr if f[4]>200]
            print(f' row y{y0}-{y1} h{y1-y0}: n={len(big)} w=',[f[2]-f[0] for f in big],' h=',[f[3]-f[1] for f in big])
