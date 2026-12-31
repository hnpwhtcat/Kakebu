import sys,json,asyncio
from m352 import boot2,async_playwright
import m352
PORT=sys.argv[1];m352.PORT=PORT
RUN=r"""([map,B,seed,han,bhp])=>{window.__s=seed;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};
 if(han)Object.assign(SAVE,{ehp:120,edmg:120,eldmg:110,elr:110,bhp:bhp||200,bdmg:110,potm:80});
 PGO(map,B);G.mt=G.pt=240;G.t=240;G.b1=G.b1k=false;G.gate300=0;G.gate600=0;G.hpAt=9999;G.hpDone=1;recalc();P.hp=P.maxhp;
 const seg={},bs=[];let curB=null,bT=0,pot=0,deaths=0,xp=0,hearts=0,onN=0,onC=0,onMax=0;const k0=G.kills;let lastSeg=-1,segT=G.t,segK=G.kills;
 const isN=e=>!e.dead&&!e.d.elite&&!e.elite&&!e.d.boss&&!e.noxp&&!e.undead&&!e.minion&&!e.fort&&!e.hd&&!e.d.herald&&!e.d.bounty&&!e.d.hero&&!e.d.duel&&!e.illu&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&onScreen(e.x,e.y,0);
 const isE=e=>!e.dead&&(e.d.elite||e.elite)&&!e.fort&&!e.hd&&!e.d.boss&&!e.d.duel&&!e.d.hero&&!e.d.bounty&&!e.d.herald&&!e.illu&&!e.minion&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle)&&onScreen(e.x,e.y,0);
 let eS=0,eM=0,wS=0,wM=0,sS=0,sM=0,txS=0,txM=0,lc=0,hurtL=0,hurtA=0,prevHp=P.hp,tx0=0,t300=null,t600=null,dsh=0,wasD=0;const tIn=new Set();
 const t0=G.t;let i=0;
 for(;i<30*900;i++){PBOT(i);
  for(const p of PK)if(!p._c){p._c=1;if(p.k==='heart')hearts++;if(p.k==='xp')xp+=p.v}
  if(P.hp<prevHp){hurtA+=prevHp-P.hp;if(G.mt>=300)hurtL+=prevHp-P.hp}
  if(P.dashT>0&&!wasD)dsh++;wasD=P.dashT>0;
  for(const t of TX)if(!tIn.has(t)){tIn.add(t);if(G.mt>=300&&typeof t.v==='number')tx0++}if(tIn.size>3000)tIn.clear();
  if(t300==null&&G.b1k)t300=G.t;
  if(i%15===0&&G.mt>=300&&!(G.boss&&!G.boss.dead)){let n=0,ne=0;for(const e of E){if(isN(e))n++;if(isE(e))ne++}onN+=n;onC++;onMax=Math.max(onMax,n);eS+=ne;eM=Math.max(eM,ne);
   let nw=0;for(const w of WARN)if(w.col==='#ff3030'&&w.k!=='arrow'&&!w.hold&&w.t>=0&&w.t<w.life)nw++;wS+=nw;wM=Math.max(wM,nw);
   const nb=SAY.filter(q=>q.o!==P).length;sS+=nb;sM=Math.max(sM,nb);const nt=TX.filter(t=>typeof t.v==='number').length;txS+=nt;txM=Math.max(txM,nt)}
  const b=G.boss&&!G.boss.dead?G.boss:null;if(b&&b!==curB){curB=b;bT=G.t}if(!b&&curB){bs.push([curB.d.name,+(G.t-bT).toFixed(0)]);curB=null}
  const sg=Math.floor(G.mt/60);if(sg!==lastSeg){if(lastSeg>=0)seg[lastSeg*10]=[+(G.t-segT).toFixed(0),G.kills-segK];lastSeg=sg;segT=G.t;segK=G.kills}
  if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}prevHp=P.hp;if(P.dead||G.over){P.dead=false;G.over=false;P.hp=P.maxhp;deaths++}
  if(G.mt>=600&&t600==null)t600=G.t;if(G.b2k)break}
 if(curB)bs.push([curB.d.name+'(미처치)',+(G.t-bT).toFixed(0)]);
 return JSON.stringify({T:+(G.t-t0).toFixed(0),mt:Math.round(G.mt),kills:G.kills-k0,seg,boss:bs,pot,hearts,xp:Math.round(xp),deaths,onAvg:+(onN/Math.max(1,onC)).toFixed(1),onMax,elAvg:+(eS/Math.max(1,onC)).toFixed(2),elMax:eM,wAvg:+(wS/Math.max(1,onC)).toFixed(2),wMax:wM,sayAvg:+(sS/Math.max(1,onC)).toFixed(2),sayMax:sM,numAvg:+(txS/Math.max(1,onC)).toFixed(1),numMax:txM,numsLate:tx0,late:t300&&t600?+(t600-t300).toFixed(0):null,hurtLate:Math.round(hurtL),hurtAll:Math.round(hurtA),dash:dsh,hold:G.tgHold||0})}"""
B={'파괴':dict(flame=4,lunge=4,desecrate=4,thunder=4,boneburst=3),'지배':dict(dpull=4,roar=4,cspear=4,grasp=4,frost=4),'저주':dict(dfog=4,rmark=4,curse=4,breath=4,bspike=3)}
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        for line in sys.argv[2].split(','):
            for m in sys.argv[3].split(','):
                for sd in [int(x) for x in sys.argv[4].split(',')]:
                    r=await pg.evaluate(RUN,[m,B[line],sd,1,int(sys.argv[5]) if len(sys.argv)>5 else 200]);print(PORT,line,m,sd,r,flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main())
