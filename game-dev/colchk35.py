from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for m in ['prairie','grave','ice']:
            print(m,await pg.evaluate("""(m)=>{PGO(m,{});const o={t:'fort',x:P.x+260,y:P.y,st:0};XPT=[o];fortSync();const F=FORT,gap=[];
 for(const s of [-1,1])for(let y=F.y-F.hh+4;y<F.y+F.hh-4;y+=3){const x=F.x+s*(F.hw-9);let hit=false;for(let dx=-8;dx<=8;dx+=2)if(obstHit(x+dx,y)){hit=true;break}if(!hit)gap.push(s+':'+Math.round(y-F.y))}
 let top=0;for(let x=F.x-F.hw+10;x<F.x+F.hw-10;x+=3){let h=false;for(let dy=-14;dy<=6;dy+=2)if(obstHit(x,F.y-F.hh+dy)){h=true;break}if(!h)top++}
 return JSON.stringify({sideGaps:gap.slice(0,12),n:gap.length,topGaps:top,gate:obstHit(F.x,F.y+F.hh-3)})}""",m))
        print('ERR',pg.er[:3])
asyncio.run(main())
