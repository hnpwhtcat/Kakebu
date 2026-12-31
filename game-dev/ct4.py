from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{const out={};for(const [t,dist] of [['orcar',120],['fmage',120],['yeti',120],['mXbow',100],['mArcher',100],['mPriest',90],['fhero',120],['archer',120],['cArcher',120]]){if(!ED[t])continue;PGO('ice',{});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];P.maxhp=P.hp=1e7;const e=spawnE(t,P.x+dist,P.y);e.spawnT=0;e.hvCd=999;let tot=0,n=0,sh=0;const h0=window.hurtP;window.hurtP=function(){const b=P.hp;h0.apply(this,arguments);if(b-P.hp>0){tot+=b-P.hp;n++}};const pre=new Set();
 for(let i=0;i<300;i++){P.swing=99;G.paused=false;G.lvQ=G.lvS=0;for(const b of EB)if(!pre.has(b)){pre.add(b);sh++}update(1/30);for(const o of E)if(o!==e&&!o.d.boss&&!o.minion)o.dead=true}window.hurtP=h0;out[t]=[Math.round(tot),n,sh,Math.round(e.h)]}return JSON.stringify(out)}"""))
        print('ERR',pg.er[:3])
asyncio.run(main())
