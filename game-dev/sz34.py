from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        r=await pg.evaluate("""()=>{PGO('ice',{thunder:1});const o={};for(const k of ['cguard','rshield','gknight','bshield','fsoldier','iknight','yeti','leon','tyrant']){const d=ED[k];if(!d)continue;const f=ANIM[d.anim].idle[0];o[k]=[+(f[3]*(d.sc||1)/AHD).toFixed(1),f[3],f[8]]}
          const kf=kFrameBy(0,'idle0');o.player=[+(kf[3]/AHD).toFixed(1),kf[3]];return JSON.stringify(o)}""")
        print(r)
        await pg.evaluate("""()=>{for(const e of E)e.dead=true;G.hpDone=1;P.hp=P.maxhp=9e9;const L=[['cguard',-60],['rshield',-30],['gknight',30],['iknight',60]];for(const [k,x] of L){const e=spawnE(k,P.x+x,P.y);e.spawnT=0;e.hp=e.max=9e9;e.stunT=99;e.f=1}P.f=1;for(let i=0;i<6;i++)update(1/30);render()}""")
        im=Image.open(io.BytesIO(await pg.screenshot())).convert('RGB');im.save('/tmp/v/size_full.png');print('ERR',pg.er[:3])
asyncio.run(main())
