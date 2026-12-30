import re,json,sys
from PIL import Image
c=open('/home/claude/kakebu/game/index.html').read()
AT={0:'anim',1:'anim3',2:'anim4',3:'anim5',4:'anim6',5:'anim7',6:'anim8',7:'anim9',8:'anim10',9:'anim11',10:'anim12',11:'anim13'}
IM={}
def im(k):
    if k not in IM: IM[k]=Image.open('/home/claude/kakebu/game/assets/'+AT[k]+'.webp').convert('RGBA')
    return IM[k]
def anim(n,which=-1):
    L=[m.start() for m in re.finditer(r'"%s":\{'%n,c)];i=L[which]+len(n)+3
    d,_=json.JSONDecoder().raw_decode(c[i:]);return d
def src(f): 
    w=f[7] if len(f)>7 else f[2];h=f[8] if len(f)>8 else f[3];return im(f[6] if len(f)>6 else 0).crop((f[0],f[1],f[0]+w,f[1]+h))
if __name__=='__main__':
  for n in ['baal','fking','lich']:
    for w in range(len(re.findall(r'"%s":\{'%n,c))):
        a=anim(n,w);print(n,w,{k:len(v) for k,v in a.items()},a['idle'][0] if 'idle' in a else '')
  for n,w in (('baal',int(sys.argv[1])),('fking',int(sys.argv[2])),('lich',int(sys.argv[3]))):
    a=anim(n,w);rows=[]
    for k,v in a.items():
        if k in('proj','pr'):continue
        ims=[src(f) for f in v];H=max(i.height for i in ims);W=sum(i.width+4 for i in ims);r=Image.new('RGBA',(W,H+4),(60,70,55,255));x=0
        for i in ims:r.paste(i,(x,H-i.height),i);x+=i.width+4
        rows.append(r)
    z=Image.new('RGB',(max(r.width for r in rows),sum(r.height for r in rows)),(60,70,55));y=0
    for r in rows:z.paste(r,(0,y));y+=r.height
    z.save(f'/tmp/b_{n}.png');print(n,z.size)
