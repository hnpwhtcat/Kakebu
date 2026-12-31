from ptestN import *
import sys,json,os
# python3 gif34.py out.gif setupJS stepJS frames steps_per_frame [map] [crop x0,y0,x1,y1] [scale]
out,SET,STEP=sys.argv[1],sys.argv[2],sys.argv[3];N=int(sys.argv[4]);K=int(sys.argv[5]);MAP=sys.argv[6] if len(sys.argv)>6 else 'prairie'
CR=tuple(map(int,sys.argv[7].split(','))) if len(sys.argv)>7 else (40,300,740,1300);SC=float(sys.argv[8]) if len(sys.argv)>8 else .5
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        await pg.evaluate(f"""()=>{{PGO('{MAP}',{{thunder:1}});document.querySelectorAll('.scr,.screen,.modal,.on').forEach(x=>{{if(x.id&&x.id!=='cv')x.classList.remove('on')}});window.STEPF=(i)=>{{{STEP}}};}}""")
        await pg.evaluate("()=>{"+SET+"}")
        F=[]
        for i in range(N):
            await pg.evaluate(f"()=>{{for(let k=0;k<{K};k++)STEPF({i}*{K}+k);render()}}");F.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop(CR))
        print('ERR',pg.er[:3]);await pg.context.browser.close()
    w,h=F[0].size;P_=[f.resize((int(w*SC),int(h*SC)),Image.LANCZOS).quantize(int(os.environ.get("QC","96")),dither=0) for f in F]
    P_[0].save(out,save_all=True,append_images=P_[1:],duration=int(1000/30*K),loop=0);print(out,len(P_))
asyncio.run(main())
