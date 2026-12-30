from ptestN import *
from PIL import ImageDraw,ImageFont
import glob
JS="""([m,main,subs,type,n])=>{PGO(m,subs);P.main=main;startDK();P.dkFlt=null;P.dkFx=null;P.dkVs=1;G.hpDone=true;E.length=0;for(const k in PKS)delete PKS[k];P.f=1;window.LL=[];
window.QQ=(k)=>{for(let i=0;i<k;i++){G.paused=false;G.lvQ=G.lvS=0;P.dkT=60;P.hp=P.maxhp;P.mp=P.mpMax;P.inv=9;P.atkCd=9;P.swing=9;P.stunT=0;for(const e of E)if(!LL.includes(e))e.dead=true;for(const e of LL)if(e.d&&!e.act)e.sp=8;SHW=null;TX=TX.filter(t=>!/데스|맹장/.test(t.v));update(1/30)}render()};
QQ(60);for(let i=0;i<n;i++){const a=(i/(n-1)-.5)*2.1,r=38+(i%3)*13,e=spawnE(type,P.x+Math.cos(a)*r,P.y+Math.sin(a)*r*.9);e.spawnT=0;e.hp=e.max=9e4;e.dmg=0;LL.push(e)}QQ(10)}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p);ft=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*CJK*Bold*',recursive=True)][0],24,index=1);CL=[]
        for nm,m,main_,subs,ty,n,btn,pre in (('원혼의 아가리','grave','x',{'maw':4},'ghoul',9,'maw',"for(const e of LL){e.cx=1;e.cxT=G.t+20}"),('죽음의 포효','ice','c',{'roar':4},'fsoldier',9,'roar','0'),('저주받은 창','grave','c',{'cspear':4},'ghoul',8,'cspear','0'),('산사태','prairie','f',{'landslide':3},'orc',8,'landslide','0')):
            await pg.evaluate(JS,[m,main_,subs,ty,n]);F=[]
            async def rec(k):
                for _ in range(k):
                    await pg.evaluate("()=>QQ(1)");im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((150,530,780,1000)).resize((504,376),Image.LANCZOS);ImageDraw.Draw(im).text((10,6),nm,font=ft,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0));F.append(im)
            await rec(6);await pg.evaluate(f"()=>{{{pre};useBtn('{btn}',0,{'0' if btn!='roar' else 'null'})}}");await rec(46);CL.append(F)
        print(pg.er[:2])
    for nm,ix in (('feel-maw-roar.gif',(0,1)),('feel-spear-landslide.gif',(2,3))):
        O=[]
        for i in range(52):
            Z=Image.new('RGB',(400,600))
            for j,k in enumerate(ix):Z.paste(CL[k][i].resize((400,298),Image.LANCZOS),(0,j*301))
            O.append(Z)
        P=[x.quantize(96,dither=0) for x in O];P[0].save(nm,save_all=True,append_images=P[1:],duration=50,loop=0)
    CL[0][20].save('/tmp/m1.png')
asyncio.run(main())
