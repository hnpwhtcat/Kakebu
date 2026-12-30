from ptestN import *
JS="""([id])=>{PGO('prairie',{});P.subs={[id]:5,landslide:1};G.hpDone=true;recalc();startDK();E.length=0;DMG={};for(let i=0;i<30*60;i++){P.dkT=20;P.mp=P.mpMax;P.hp=P.maxhp;while(E.filter(e=>!e.dead).length<8){const a=Math.random()*6.28,e=spawnE('orc',P.x+Math.cos(a)*55,P.y+Math.sin(a)*60);if(!e)break;e.spawnT=0;e._c=1}HPV=null;PBOT(i+9)}const r={};for(const k in DMG)r[k]=Math.round(DMG[k]/60/skBase()*10)/10;return JSON.stringify(r)}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for id in ('lunge','thunder','grasp'):
            for _ in range(2):print(id,await pg.evaluate(JS,[id]))
        print(pg.er[:2])
asyncio.run(main())
