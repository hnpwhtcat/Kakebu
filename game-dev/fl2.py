from fl1 import *
from PIL import ImageDraw,ImageFont
from tas import legs
if __name__=='__main__':
    Z=Image.new('RGB',(1750,1380),(136,146,130));dr=ImageDraw.Draw(Z)
    for i,n in enumerate(['idle0','idle4','walk0','walk2','walk5','atk0','atk1','atk2','atk3','atk4','watk4','dash1','cast3','atkh3','roar3']):
        a,ax,ay=D[n];im=Image.fromarray(a);x,y=i%5*350,i//5*460;q=im.resize((im.width*4,im.height*4),0);Z.paste(q,(x,y+15),q);dr.text((x,y),n)
        for v in range(0,100,10):dr.line([x+v*4,y+12,x+v*4,y+15],fill=(255,0,0));dr.line([x,y+15+v*4,x+4,y+15+v*4],fill=(255,0,0))
        for g in legs(a)[:7]:dr.line([x+g[1][0]*4,y+15+g[1][1]*4,x+g[2][0]*4,y+15+g[2][1]*4],fill=(0,255,0),width=2)
    Z.save('/tmp/f2.png')
