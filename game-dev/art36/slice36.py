import numpy as np,json,sys
from PIL import Image
def segs(on,gap):
    out=[];i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j:j+gap].any(): j+=1
            out.append([i,j]);i=j
        i+=1
    return out
def auto(path,rg=12,cg=10,minr=20):
    im=Image.open(path).convert('RGBA');a=np.asarray(im)[...,3]
    R=[r for r in segs((a>20).sum(1)>1,rg) if r[1]-r[0]>=minr];out=[]
    for r0,r1 in R:
        band=a[r0:r1];C=[c for c in segs((band>20).sum(0)>1,cg) if c[1]-c[0]>=8]
        row=[]
        for c0,c1 in C:
            sub=a[r0:r1,c0:c1];ys=np.where((sub>20).any(1))[0]
            row.append([int(c0),int(r0+ys[0]),int(c1-c0),int(ys[-1]-ys[0]+1)])
        out.append(row)
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        R=auto(f);print(f.split('/')[-1],[len(r) for r in R],[ (r[0][3] if r else 0) for r in R])
