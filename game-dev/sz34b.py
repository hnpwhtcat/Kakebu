from ptestN import *
import numpy as np
async def shot(pg):return np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')).astype(int)
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        await pg.evaluate("()=>{PGO('ice',{thunder:1});G.hpDone=1;P.hp=P.maxhp=9e9;for(const e of E)e.dead=true;for(let i=0;i<5;i++)update(1/30);window.HIDEP=0}")
        async def meas(js):
            await pg.evaluate("()=>{for(const e of E)e.dead=true;E=E.filter(e=>!e.dead);TX=[];FX=[];P.x=P.x;render()}");a=await shot(pg)
            await pg.evaluate("()=>{"+js+";TX=[];render()}");b=await shot(pg)
            m=np.abs(a-b).sum(-1)>40;ys,xs=np.where(m)
            return (int(ys.max()-ys.min()),int(xs.max()-xs.min())) if len(ys) else None
        # player: compare with player moved far away
        await pg.evaluate("()=>{window.PX0=P.x}")
        for k in ['cguard','rshield','gknight','iknight','leon']:
            print(k,await meas(f"const e=spawnE('{k}',P.x+70,P.y);e.spawnT=0;e.stunT=99;e.hp=e.max=9e9;e.f=1;E=E.filter(o=>o===e||!o.dead)"))
        await pg.evaluate("()=>{P.x+=0}")
        print('ERR',pg.er[:3])
asyncio.run(main())
