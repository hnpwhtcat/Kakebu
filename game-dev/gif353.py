import sys,io,os,asyncio
from PIL import Image
from m352 import boot2,async_playwright
import m352
# python3 gif353.py PORT out.gif MAP setupJS stepJS frames K [crop] [scale] [pre]
PORT,out,MAP,SET,STEP=sys.argv[1:6];N=int(sys.argv[6]);K=int(sys.argv[7]);m352.PORT=PORT
CR=tuple(map(int,sys.argv[8].split(','))) if len(sys.argv)>8 else (0,180,390,620);SC=float(sys.argv[9]) if len(sys.argv)>9 else 1
PRE=int(sys.argv[10]) if len(sys.argv)>10 else 0
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        await pg.evaluate(f"()=>{{window.__s=4242;Math.random=()=>{{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff}};PGO('{MAP}',{{}});document.querySelectorAll('.scr,.screen,.modal,.on').forEach(x=>{{if(x.id&&x.id!=='cv')x.classList.remove('on')}});window.STEPF=(i)=>{{{STEP}}};}}")
        await pg.evaluate("()=>{"+SET+"}")
        if PRE:await pg.evaluate(f"()=>{{for(let k=0;k<{PRE};k++)STEPF(-1)}}")
        F=[]
        for i in range(N):
            await pg.evaluate(f"()=>{{for(let k=0;k<{K};k++)STEPF({i}*{K}+k);render()}}");F.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop(CR))
        print('ERR',pg.er[:3])
    w,h=F[0].size;P_=[f.resize((int(w*SC),int(h*SC)),Image.LANCZOS).quantize(int(os.environ.get("QC","96")),dither=0) for f in F]
    P_[0].save(out,save_all=True,append_images=P_[1:],duration=int(1000/30*K),loop=0);print(out,len(P_),os.path.getsize(out)//1024,'KB')
asyncio.run(main())
