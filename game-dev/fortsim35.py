from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for m in ['ice','prairie','grave']:
            r=await pg.evaluate("""(m)=>{PGO(m,{flame:4,lunge:4,desecrate:4,thunder:4,boneburst:3});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;const o={t:'fort',x:P.x+300,y:P.y,st:0};XPT=[o];fortSync();P.x=FORT.x;P.y=FORT.y+30;const wall=obstHit(FORT.x,FORT.y-FORT.hh)||obstHit(FORT.x-60,FORT.y-FORT.hh+2),gate=obstHit(FORT.x,FORT.y+FORT.hh-2);let log=[],t0=G.t;
 for(let i=0;i<30*120;i++){PBOT(i);if(P.hp<P.maxhp*.4)P.hp=P.maxhp;if(o.st!==G._ls){G._ls=o.st;log.push(o.st+'@'+(G.t-t0).toFixed(0))}if(o.st===5){P.x=FORT.sh.x;P.y=FORT.sh.y+4;update(1/30);break}}
 const inside=E.filter(e=>!e.dead&&!e.fort&&fortIn(e.x,e.y,0)).length,out=E.filter(e=>!e.dead&&!e.fort).length;
 return JSON.stringify({log,st:o.st,open:!!document.getElementById('fortPick'),wall,gate,inside,out,ev:(G.rlE||[]).slice(-5)})}""",m)
            print(m,r)
            await pg.evaluate("()=>{const el=document.getElementById('fortPick');if(el){el.querySelector('button[data-k=atk]').click()}}")
            print(await pg.evaluate("()=>JSON.stringify({fbl:P.fbl,pa:P.pa,st:FORT.o.st,p:G.paused})"))
        print('ERR',pg.er[:4])
asyncio.run(main())
