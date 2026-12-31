from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{PGO('ice',{});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];P.maxhp=P.hp=1e7;const e=spawnE('fmage',P.x+120,P.y);e.spawnT=0;const L=[];
 for(let i=0;i<120;i++){P.swing=99;G.paused=false;update(1/30);if(i%10===0)L.push([e.act,e.cd&&e.cd.toFixed(2),Math.round(e.x-P.x),EB.length,e.stunT,e.frozen,e.down,G.freeze,e.fearT].join(','))}return L.join(' | ')+' beh='+e.d.beh}"""))
        print('ERR',pg.er[:3])
asyncio.run(main())
