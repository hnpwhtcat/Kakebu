# 경고 그림(tg39) 가볍게: 안쪽 투명도 절반, 테두리는 바깥 2px 깎아 얇게 + 80%로 연하게. 원본 art48/tg39_orig.webp → newassets/tg39.webp
from PIL import Image,ImageFilter
import numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))
im=Image.open(D+'/tg39_orig.webp').convert('RGBA');a=np.array(im).astype(np.float32)
A=a[...,3];m=Image.fromarray(((A>24)*255).astype(np.uint8))
inner=np.array(m.filter(ImageFilter.MinFilter(11)))>0   # 테두리(약 5px) 안쪽
keep=np.array(m.filter(ImageFilter.MinFilter(5)))>0     # 바깥 2px 깎음
rim=(A>0)&~inner
A2=A*np.where(inner,.5,np.where(keep,.8,0.))
a[...,3]=A2
Image.fromarray(a.clip(0,255).astype(np.uint8)).save(D+'/../newassets/tg39.webp',quality=90,method=6)
print('ok',im.size)
