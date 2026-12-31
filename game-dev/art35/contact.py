import json,sys
from PIL import Image,ImageDraw
J=json.load(open('frames.json'))
for grp in sys.argv[1:]:
    keys=grp.split(',');rows=[]
    for k in keys:
        for rn,L in J[k].items():
            ims=[Image.open(f'frames/{k}/{l["f"]}') for l in L];s=70/max(max(i.height for i in ims),1)
            ims=[i.resize((max(1,int(i.width*s)),max(1,int(i.height*s)))) for i in ims];rows.append((k+':'+rn,ims))
    W=max(110+sum(i.width+4 for i in r) for _,r in rows);H=len(rows)*74
    o=Image.new('RGB',(W,H),(70,90,70));d=ImageDraw.Draw(o)
    for j,(n,r) in enumerate(rows):
        d.text((2,j*74+30),n,fill=(255,255,255));x=110
        for i in r: o.paste(i,(x,j*74+(72-i.height)),i);x+=i.width+4
    o.save('/tmp/pv/c_'+keys[0]+'.png')
