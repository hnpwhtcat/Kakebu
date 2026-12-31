import sys,json,asyncio
from m352 import boot2,async_playwright
import m352
PORT=sys.argv[1];m352.PORT=PORT
RUN=r"""([map,B,seed,han])=>{window.__s=seed;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};
 if(han)Object.assign(SAVE,{ehp:120,edmg:120,eldmg:110,elr:110,bhp:200,bdmg:110,potm:80});
 PGO(map,B);G.mt=G.pt=240;G.t=240;G.b1=G.b1k=false;G.gate300=0;G.gate600=0;G.hpAt=9999;G.hpDone=1;recalc();P.hp=P.maxhp;
 const seg={},bs=[];let curB=null,bT=0,pot=0,deaths=0,xp=0,hearts=0,onN=0,onC=0,onMax=0;const k0=G.kills;let lastSeg=-1,segT=G.t,segK=G.kills;
 const isN=e=>!e.dead&&!e.d.elite&&!e.elite&&!e.d.boss&&!e.noxp&&!e.undead&&!e.minion&&!e.fort&&!e.hd&&!e.d.herald&&!e.d.bounty&&!e.d.hero&&!e.d.duel&&!e.illu&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&onScreen(e.x,e.y,0);
 const t0=G.t;let i=0;
 for(;i<30*900;i++){PBOT(i);
  for(const p of PK)if(!p._c){p._c=1;if(p.k==='heart')hearts++;if(p.k==='xp')xp+=p.v}
  if(i%15===0&&G.mt>=300&&!(G.boss&&!G.boss.dead)){let n=0;for(const e of E)if(isN(e))n++;onN+=n;onC++;onMax=Math.max(onMax,n)}
  const b=G.boss&&!G.boss.dead?G.boss:null;if(b&&b!==curB){curB=b;bT=G.t}if(!b&&curB){bs.push([curB.d.name,+(G.t-bT).toFixed(0)]);curB=null}
  const sg=Math.floor(G.mt/60);if(sg!==lastSeg){if(lastSeg>=0)seg[lastSeg*10]=[+(G.t-segT).toFixed(0),G.kills-segK];lastSeg=sg;segT=G.t;segK=G.kills}
  if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}if(P.dead||G.over){P.dead=false;G.over=false;P.hp=P.maxhp;deaths++}
  if(G.b2k)break}
 if(curB)bs.push([curB.d.name+'(미처치)',+(G.t-bT).toFixed(0)]);
 return JSON.stringify({T:+(G.t-t0).toFixed(0),mt:Math.round(G.mt),kills:G.kills-k0,seg,boss:bs,pot,hearts,xp:Math.round(xp),deaths,onAvg:+(onN/Math.max(1,onC)).toFixed(1),onMax})}"""
B={'파괴':dict(flame=4,lunge=4,desecrate=4,thunder=4,boneburst=3),'지배':dict(dpull=4,roar=4,cspear=4,grasp=4,frost=4),'저주':dict(dfog=4,rmark=4,curse=4,breath=4,bspike=3)}
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        for line in sys.argv[2].split(','):
            for m in sys.argv[3].split(','):
                for sd in [int(x) for x in sys.argv[4].split(',')]:
                    r=await pg.evaluate(RUN,[m,B[line],sd,1]);print(PORT,line,m,sd,r,flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main())
