from ptestN import *
import sys
JS=sys.argv[1];OUT=sys.argv[2];N=int(sys.argv[3]) if len(sys.argv)>3 else 1;STEP=int(sys.argv[4]) if len(sys.argv)>4 else 2;MAP=sys.argv[5] if len(sys.argv)>5 else 'ice'
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        if len(sys.argv)>6: await pg.set_viewport_size({'width':int(sys.argv[6]),'height':int(sys.argv[7])});await pg.evaluate('()=>{try{resize()}catch(e){}}')
        await pg.evaluate(f"""()=>{{PGO('{MAP}',{{thunder:1}});P.hp=P.maxhp=9e4;for(const e of E)e.dead=true;P.f=1;document.querySelectorAll('.scr,.screen,.modal,.on').forEach(x=>{{if(x.id&&x.id!=='cv')x.classList.remove('on')}});
 window.QQ=(n)=>{{for(let i=0;i<n;i++){{G.paused=false;G.lvQ=G.lvS=0;P.hp=Math.max(P.hp,1);P.stunT=0;update(1/30)}}SHW=null;render()}};QQ(20)}}""")
        await pg.evaluate("()=>{"+JS+"}")
        F=[]
        for i in range(N):
            await pg.evaluate(f"()=>{{if(window.STEPJS)STEPJS({i});QQ({STEP})}}");F.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))
        print('ERR',pg.er[:3]);await pg.context.browser.close()
    if N==1:F[0].save(OUT)
    else:
        P=[x.resize((390,422)).quantize(200,dither=0) if False else x.crop((0,150,780,1350)).resize((390,600)).quantize(220,dither=0) for x in F];P[0].save(OUT,save_all=True,append_images=P[1:],duration=67*STEP//2,loop=0)
asyncio.run(main())
