import json,sys
from PIL import Image
J=json.load(open('frames.json'));k=sys.argv[1];sc=float(sys.argv[2]) if len(sys.argv)>2 else .5
rows=J[k];W=0;Hh=0
ims=[[Image.open('frames/'+f['f']) if f else None for f in r] for r in rows]
rw=[sum(int(i.width*sc)+6 for i in r if i) for r in ims];rh=[max(int(i.height*sc) for i in r if i)+6 for r in ims]
out=Image.new('RGBA',(max(rw),sum(rh)),(90,140,90,255))
y=0
for r,h in zip(ims,rh):
  x=0
  for i in r:
    if not i:continue
    j=i.resize((int(i.width*sc),int(i.height*sc)),Image.LANCZOS);out.alpha_composite(j,(x,y+h-6-j.height));x+=j.width+6
  y+=h
out.save('/tmp/v/c_'+k+'.png');print(out.size)
