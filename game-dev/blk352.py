import sys
from m352 import *
T="""([t,mode])=>{PGO(t==='fmage'||t==='orcar'?'ice':'grave',{bwall:5});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];P.maxhp=P.hp=1e7;const e=spawnE(t,P.x+110,P.y);e.spawnT=0;e.x=P.x+110;e.y=P.y;let tot=0,n=0,sh=0,ws=0;const pre=new Set();P.f=1;P.aimD=0;
 for(let i=0;i<450;i++){P.swing=99;G.paused=false;G.lvQ=G.lvS=0;P.mp=999;
  if(mode==='wall'&&i%60===0){P.bwCd=0;for(const k in P)if(/^bw/.test(k)&&typeof P[k]==='number'&&k!=='bwN')P[k]=0;P.s7cd=0;try{useBtn('bwall',.7,0)}catch(err){ws=-1}}
  if(mode==='guard'){P.gHold=true;P.gEl=0;P.guard=true;P.guardT=Math.max(P.guardT,.2)}
  for(const b of EB)if(!pre.has(b)){pre.add(b);sh++}const h=P.hp;update(1/30);if(h-P.hp>0){tot+=h-P.hp;n++}e.hp=e.max;for(const o of E)if(o!==e)o.dead=true}return [Math.round(tot),n,sh,ws]}"""
async def m():
    async with async_playwright() as p:
        pg=await boot2(p)
        for t in ('archer','mArcher','mXbow','fmage','orcar'):
            print(t,[await pg.evaluate(T,[t,md]) for md in ('none','wall','guard')],flush=True)
        print('ERR',pg.er[:3])
asyncio.run(m())
