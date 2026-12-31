import sys,asyncio
from m352 import boot2,async_playwright
import m352
m352.PORT=sys.argv[1]
RUN=r"""([map,B,seed])=>{window.__s=seed;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};
 Object.assign(SAVE,{ehp:120,edmg:120,eldmg:110,elr:110,bhp:200,bdmg:110,potm:80});PGO(map,B);G.mt=G.pt=G.t=360;G.b1=G.b1k=true;G.gate600=0;G.hpAt=9999;G.hpDone=1;recalc();P.hp=P.maxhp;
 const ok=e=>!e.dead&&!e.d.elite&&!e.elite&&!e.d.boss&&!e.noxp&&!e.undead&&!e.minion&&!e.fort&&!e.d.herald&&!e.d.bounty&&!e.d.hero&&!e.d.duel&&!e.illu&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&onScreen(e.x,e.y,0);
 let best=0,bestC='',sum=0,c=0,hdMax=0,over=0;const wk=[];const ow=window.packWake;window.packWake=function(K){if(K.idle)wk.push(G.t);return ow.apply(this,arguments)};
 for(let i=0;i<30*400;i++){PBOT(i);if(P.hp<P.maxhp*.35)P.hp+=P.maxhp*.35;if(P.dead||G.over){P.dead=false;G.over=false;P.hp=P.maxhp}
  if(i%15===0&&!(G.boss&&!G.boss.dead)){const C={pk:0,camp:0,inc:0,hd:0};for(const e of E)if(ok(e)){if(e.hd)C.hd++;else if(e.pk)C.pk++;else if(e.camp)C.camp++;else C.inc++}const n=C.pk+C.camp+C.inc;hdMax=Math.max(hdMax,C.hd);sum+=n;c++;if(n>15)over++;if(n>best){best=n;const w3=wk.filter(t=>G.t-t<4).length;bestC=JSON.stringify(C)+' 4초안에 깬 무리 '+w3}}
  if(G.mt>=598)break}
 window.packWake=ow;return JSON.stringify({avg:+(sum/Math.max(1,c)).toFixed(1),max:best,at:bestC,over15pct:Math.round(over/Math.max(1,c)*100),hdMax,wakes:wk.length,T:Math.round(G.t-360)})}"""
B=dict(dpull=4,roar=4,cspear=4,grasp=4,frost=4)
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        for m in ('grave','prairie','ice'):
            r=await pg.evaluate(RUN,[m,B,int(sys.argv[2])]);print(sys.argv[1],m,sys.argv[2],r,flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main())
