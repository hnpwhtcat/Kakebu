from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{PGO('prairie',{thunder:1});const o={};const nm=Object.keys(DKW.b);for(const q of [null,'f','c','x']){P.main=q;startDK();const im=[];for(const n of nm){const f=kFrameBy(1,n);if(!f||!ASSET[f[6]]&&f[6]!=='dk2'&&f[6]!=='kl')im.push(n);else{const A=ASSET[f[6]];if(A&&(f[0]+f[2]>A.width||f[1]+f[3]>A.height))im.push('밖'+n)}}o[q||'기본']=[im.length,kFrameBy(1,'idle0')[6]]}return JSON.stringify(o)}"""))
        for q in ("null","'f'","'c'","'x'"):
            r=await pg.evaluate("(q)=>{PGO('grave',{flame:4,lunge:4,dpull:4,roar:4,maw:3,dfog:3,cspear:3});P.main=q;startDK();for(let i=0;i<900;i++){P.dkT=50;P.hp=P.maxhp;P.pot=9;PBOT(i);if(i%5===0)render()}return [G.over,P.main,kFrameBy(1,'atk2')[6]]}",eval(q.replace('null','None')));print(q,r)
        print('ERR',pg.er[:4])
asyncio.run(main())
