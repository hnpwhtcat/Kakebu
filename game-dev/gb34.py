from ptestN import *
from PIL import ImageDraw,ImageFont
import glob
JS="""([m,t,av])=>{PGO(m,{});P.main='c';G.mt=t==='bargul'?300:600;P.lv=22;G.hpDone=true;recalc();E.length=0;for(const k in PKS)delete PKS[k];startDK();P.dkFlt=null;P.dkFx=null;P.dkVs=1;window.b=spawnE(t,P.x+44,P.y);b.spawnT=0;G.boss=b;b.hp=b.max=1e7;b.a2=b.a3=b.a4=b.cd2=b.cd3=99;b.a1=b.cd=.2;b.st=0;window.AV=av;window.QQ=()=>{for(let i=0;i<1;i++){G.paused=false;G.lvQ=G.lvS=0;P.dkT=60;P.maxhp=180;P.hp=180;b.a2=b.a3=b.a4=b.cd2=b.cd3=99;b.a1=Math.min(b.a1||9,.5);b.cd=Math.min(b.cd||9,.5);for(const e of E)if(e!==b)e.dead=true;const dx=b.x-P.x,dy=b.y-P.y,d=Math.hypot(dx,dy)||1;let vx=0,vy=0;if(AV&&WARN.length){vx=-dx/d;vy=0}else if(d>30&&!WARN.length){vx=dx/d;vy=dy/d}P.x+=vx*P.spd/30;P.y+=vy*P.spd/30;P.moving=!!vx;P.f=dx<0?-1:1;update(1/30)}render()};for(let i=0;i<8;i++)QQ()}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p);ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],22,index=1);CL=[]
        for nm,m,t,a in (('붙어 있으면 맞는다','ice','lich',0),('원 밖으로 나가면 안 맞는다','ice','lich',1)):
            await pg.evaluate(JS,[m,t,a]);F=[]
            for _ in range(64):
                await pg.evaluate("()=>QQ()");im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((90,500,720,1000)).resize((400,317),Image.LANCZOS);ImageDraw.Draw(im).text((8,5),nm,font=ft,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0));F.append(im)
            CL.append(F)
        print(pg.er[:2])
    O=[]
    for i in range(64):
        Z=Image.new('RGB',(400,637));Z.paste(CL[0][i],(0,0));Z.paste(CL[1][i],(0,320));O.append(Z)
    P=[x.quantize(96,dither=0) for x in O];P[0].save('boss-warn.gif',save_all=True,append_images=P[1:],duration=50,loop=0)
    W=Image.new('RGB',(1600,1274))
    for i in range(8):W.paste(O[6+i*4],(i%4*400,i//4*637))
    W.save('/tmp/bw.png')
asyncio.run(main())
