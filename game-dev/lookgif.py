from ptestN import *
from PIL import ImageDraw,ImageFont
import glob
async def main():
    async with async_playwright() as p:
        pg=await boot(p);AL={}
        for q,mp in(('null','grave'),('"f"','grave'),('"c"','ice'),('"x"','grave')):
            await pg.evaluate(f"""()=>{{PGO('{mp}',{{thunder:1}});P.main={q};startDK();P.dkT=99;P.hp=P.maxhp=9e4;for(const e of E)e.dead=true;P.f=1;document.querySelectorAll('.scr,.screen,.modal,.on').forEach(x=>{{if(x.id&&x.id!=='cv')x.classList.remove('on')}});
 window.QQ=(n,mv)=>{{for(let i=0;i<n;i++){{G.paused=false;G.lvQ=G.lvS=0;P.dkT=99;P.hp=P.maxhp;P.stunT=0;P.moving=!!mv;if(mv){{P.x+=P.spd/30*mv;P.f=mv;P.ax=mv;P.ay=0}}update(1/30);if(mv){{P.moving=true;P.f=mv}}}}SHW=null;TX=TX.filter(t=>!/데스/.test(t.v));render()}};QQ(50,0)}}""")
            F=[]
            async def rec(n,mv=0,js='0'):
                await pg.evaluate("()=>{"+js+"}")
                for _ in range(n):
                    await pg.evaluate(f"()=>QQ(2,{mv})");F.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((190,560,590,960)))
            await rec(12);await rec(12,1);await rec(26,0,"for(const e of E)e.dead=true;for(let i=0;i<4;i++){const e=spawnE(G.map==='prairie'?'goblin':G.map==='ice'?'fsoldier':'ghoul',P.x+40+i*7,P.y-14+i*9);e.spawnT=0;e.hp=e.max=9e5}")
            await rec(8,0,"for(const e of E)e.dead=true");AL[q]=F
        print(len(F),pg.er[:3]);await pg.context.browser.close()
    ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],24,index=1);O=[]
    for i in range(len(F)):
        Z=Image.new('RGB',(800,800));d=ImageDraw.Draw(Z)
        for j,(k,nm) in enumerate(zip(AL,('기본','파괴','지배','저주'))):Z.paste(AL[k][i],(j%2*400,j//2*400));d.text((j%2*400+10,j//2*400+6),nm,fill=(255,255,255),font=ft,stroke_width=2,stroke_fill=(0,0,0))
        O.append(Z)
    P=[x.quantize(200,dither=0) for x in O];P[0].save('dk-game.gif',save_all=True,append_images=P[1:],duration=67,loop=0)
    W=Image.new('RGB',(1600,1600))
    for i,k in enumerate((4,18,30,40)):W.paste(O[k],(i%2*800,i//2*800))
    W.save('/tmp/lg.png')
asyncio.run(main())
