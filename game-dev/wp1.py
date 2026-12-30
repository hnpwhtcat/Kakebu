from fl4 import *
import fl4
GP={'x':[(322,290,1122),(1560,290,2300),(325,790,1122),(1505,795,2298),(322,1312,1122),(1495,1312,2300)],
    'c':[(325,262,1095),(1512,262,2270),(325,784,1095),(1515,784,2270),(328,1312,1095),(1515,1307,2270)]}
CUT={'x':[50,95,40,50,55,32],'c':[24,34,26,40,28,36]}
def weapon(p,i):
    im=Image.open(f'dknew2/wpn_{p}.png').convert('RGBA');q=im.width/2352;gx,gy,tx=GP[p][i];x0=int((i%2)*1176);y0=gy-196
    c=im.crop((round(x0*q),round(y0*q),round((x0+1176)*q),round((y0+392)*q))).resize((round(1176*Q),round(392*Q)),Image.BOX)
    a=np.array(c).astype(np.float32);a[a[...,3]<90]=0
    if p=='x' and i in(2,5):   # 작은 화면에서도 물결·마디가 읽히게 세로로 조금 키운다
        f=1.3 if i==2 else 1.28;h=a.shape[0];cy=196*Q;yy=(np.arange(h)-cy)/f+cy;yi=np.clip(np.round(yy).astype(int),0,h-1);a=a[yi]
    if p=='x' and i==5:        # 뼈는 어둡게 누르고 마디 사이를 뼈색으로 이어 준다
        l=a[...,:3].mean(2,keepdims=True);a[...,:3]=(a[...,:3]*.55+l*.45)*np.array([1.0,.97,.93]);al=a[...,3]>0;jn=al&(np.abs(np.arange(a.shape[0])[:,None]-0)<1e9)
        dk=al&(a[...,:3].max(2)<95);a[dk,:3]=a[dk,:3]*.5+np.array([112,102,104.])*.5
        r=a[...,:3];a[...,:3]=np.clip(r*1.1,0,255);return a,(gx-x0,196),(tx-x0,196),CUT[p][i]
    # 외곽 검은 선은 작은 화면에서 칼을 까맣게 만들어서 얇게 벗긴다
    m=a[...,3]>0;ed=m&~N.binary_erosion(m,iterations=max(1,int(5*Q)));dk=a[...,:3].max(2)<45;a[ed&dk]=0
    r=a[...,:3];a[...,:3]=np.clip((r-10)*1.25+6,0,255)
    return a,(gx-x0,196),(tx-x0,196),CUT[p][i]
EYE=dict(f=(255,150,50),c=(215,242,255),x=(205,120,255))
def shot(n,p,i,t):
    SWD[p]=weapon(p,i);import gear2;gear2._c.clear();return natural(n,p,t,EYE[p])
if __name__=='__main__':
    ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],24,index=1);k=5;W,H=104,96
    for p,nm in(('c','지배'),('x','저주')):
        Z=Image.new('RGB',(W*k*3,H*k*2),(74,80,56));d=ImageDraw.Draw(Z)
        for i in range(6):
            o,ax,ay=shot('idle4',p,i,4);C=Image.new('RGBA',(W,H));C.paste(o,(int(round(42-ax)),int(round(H-4-ay))));C=C.resize((W*k,H*k),0);x,y=i%3*W*k,i//3*H*k;Z.paste(C,(x,y),C);d.text((x+12,y+8),f'{nm} {i+1}',fill=(235,235,235),font=ft)
        Z.save(f'weapon-{"rule" if p=="c" else "curse"}.png')
