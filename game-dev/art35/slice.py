# 받은 시트를 줄·칸으로 자른다 -> frames/<key>/<row>_<i>.png, frames.json
import numpy as np, os, json, sys
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__));A='/mnt/project-files/art/'
SUM=['idle',4,'walk',6,'atk',6,'atk2',6,'hit',2,'death',6,'rise',6]
SP={
 'iknight':('remake1/frost_knight.png',['idle',4,'walk',6,'atk',6,'block',2,'hit',2,'death',6]),
 'gguard':('remake1/fallen_guardian.png',['idle',4,'walk',6,'atk',6,'block',2,'hit',2,'death',6]),
 'mFrost':('remake1/frost_skeleton.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6,'rise',6]),
 'mking':('remake1/mage_king.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'fsoldier':('remake1/frozen_soldier.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'fassn':('remake1/frost_assassin.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6,'pr',4]),
 'bloat':('remake1/bloated_corpse.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'fhero':('remake1/fallen_hero.png',['idle',4,'walk',6,'atk',6,'atk2',6,'atk3',6,'atk4',6,'hit',2,'death',6,'pr',4]),
 'hDrum':('remake1/goblin_drummer.png',['idle',4,'walk',6,'atk',6,'dodge',4,'hit',2,'death',6]),
 'mImp':('remake1/fire_imp.png',SUM),'mDig':('remake1/skeleton_digger.png',SUM),'mSquire':('remake1/fallen_squire.png',SUM),
 'mPriest':('remake1/blue_zealot.png',SUM),'mIce':('remake1/frost_spirit.png',SUM),'mWraith':('remake1/wraith_guard.png',SUM),
 'mXbow':('remake1/fallen_xbow.png',['idle',4,'walk',6,'atk',6,'atk2',6,'hit',2,'death',6,'pr',5,'rise',6]),
 'mWisp':('remake1/blue_wisp.png',['idle',4,'walk',6,'atk',6,'atk2',6,'hit',2,'death',6,'_',5,'rise',6]),
 'mArcher':('remake1/wraith_archer.png',['idle',5,'walk',6,'atk',6,'atk2',6,'hit',2,'death',6,'pr',4,'rise',6]),
 'sKnight':('inbox1/dark_knight.png',['idle',4,'walk',6,'atk',6,'atk2',6,'block',2,'hit',2,'death',6]),
 'yeti':('mobs_ice/yeti.png',['idle',4,'walk',6,'atk',6,'atk2',4,'hit',2,'death',6]),
 'yetiE':('mobs_ice/yeti_armored_iron.png',['idle',4,'walk',6,'atk',6,'atk2',4,'hit',2,'death',6]),
 'fmage':('mobs_ice/frost_mage_wolf.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'iblade':('mobs_ice/ice_blade_beast.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'ibrute':('mobs_ice/iron_brute.png',['idle',4,'walk',6,'atk',6,'hit',2,'death',6]),
 'tfx':('quality1/telegraph_dodge_fx.png',['tc',6,'tk',6,'tl',6,'ds',6,'dr',4,'dw',6]),
 'ifx':('mobs_ice/ice_fx.png',['sp',4,'si',6,'sl',4,'hl',6,'br',4]),
}
def segs(on,gap):
    out=[];i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or on[j:j+gap].any()): j+=1
            out.append([i,j]);i=j
        i+=1
    return out
def splitw(prof,a,b):
    lo=a+int((b-a)*.25);hi=a+int((b-a)*.75);c=lo+int(np.argmin(prof[lo:hi]));return [a,c],[c,b]
def rows(al,R):
    pr=(al>24).sum(1).astype(float);S=[s for s in segs(pr>2,8) if s[1]-s[0]>=10]
    while len(S)>R: # 가장 작은 띠를 이웃과 합치기
        m=min(range(len(S)),key=lambda i:(al[S[i][0]:S[i][1]]>24).sum());
        if m==0: S[0:2]=[[S[0][0],S[1][1]]]
        elif m==len(S)-1: S[-2:]=[[S[-2][0],S[-1][1]]]
        else:
            k=m-1 if S[m][0]-S[m-1][1]<S[m+1][0]-S[m][1] else m
            S[k:k+2]=[[S[k][0],S[k+1][1]]]
    sm=nd.uniform_filter1d(pr,9)
    while len(S)<R:
        m=max(range(len(S)),key=lambda i:S[i][1]-S[i][0]);a,b=splitw(sm,*S[m]);S[m:m+1]=[a,b]
    return S
def cols(al,N):
    pc=(al>24).sum(0).astype(float);S=[s for s in segs(pc>0,5) if s[1]-s[0]>=4]
    mass=lambda s:(al[:,s[0]:s[1]]>24).sum()
    S=[s for s in S if mass(s)>60]
    while len(S)>N:
        # 아주 가까운 조각은 합치고, 아니면 가장 작은 것을 버린다
        g=[S[i+1][0]-S[i][1] for i in range(len(S)-1)];m=min(range(len(S)),key=lambda i:mass(S[i]))
        i=int(np.argmin(g))
        if g[i]<12 and min(mass(S[i]),mass(S[i+1]))<.25*max(mass(s) for s in S): S[i:i+2]=[[S[i][0],S[i+1][1]]]
        else: S.pop(m)
    sm=nd.uniform_filter1d(pc,7)
    while len(S)<N:
        m=max(range(len(S)),key=lambda i:S[i][1]-S[i][0]);a,b=splitw(sm,*S[m]);S[m:m+1]=[a,b]
    return S
def run(keys):
    J=json.load(open(H+'/frames.json')) if os.path.exists(H+'/frames.json') else {}
    for k in keys:
        f,spec=SP[k];im=np.asarray(Image.open(A+f).convert('RGBA'));al=im[...,3]
        names=spec[0::2];cnt=spec[1::2];RS=rows(al,len(names));os.makedirs(H+'/frames/'+k,exist_ok=True);O={}
        for (y0,y1),rn,n in zip(RS,names,cnt):
            band=al[y0:y1];CS=cols(band,n);L=[]
            for i,(x0,x1) in enumerate(CS):
                sub=im[y0:y1,x0:x1];m=sub[...,3]>24;ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0]
                if not len(ys): continue
                cy0,cy1,cx0,cx1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;c=sub[cy0:cy1,cx0:cx1]
                fn=f'{rn}_{i}.png';Image.fromarray(c).save(H+f'/frames/{k}/{fn}');L.append({'f':fn,'x':int(x0+cx0),'y':int(y0+cy0),'w':int(cx1-cx0),'h':int(cy1-cy0),'by':int(y0+cy1)})
            O[rn]=L
        J[k]=O;print(k,{r:[l['h'] for l in v] for r,v in O.items()})
    json.dump(J,open(H+'/frames.json','w'))
if __name__=='__main__': run(sys.argv[1:] or list(SP))
