from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{PGO('ice',{});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];P.maxhp=P.hp=1e7;const e=spawnE('idrake',P.x+70,P.y);e.spawnT=0;e.hvCd=999;e.cd=99;e.cd2=0;const L=[];let t=0;
 for(let i=0;i<75;i++){P.swing=99;G.paused=false;update(1/30);t+=1/30;if(i%5===0)L.push(t.toFixed(2)+':'+(e.act||'-')+':'+(P.slowT>0?P.slowT.toFixed(2):'0'))}return L.join(' ')}"""))
        print('ERR',pg.er[:3])
asyncio.run(main())
