from ptestN import *
JS=r"""([m,B,mainF,nx,boss])=>{const BH=boss;let bdm=0,k0=0;let KK=0,R={},pd=0,use=0,crowd=0,ttk=[];const t0=performance.now();PGO(m,B);G.hpDone=true;P.main=mainF;recalc();P.hp=P.maxhp;P.mpMax=Math.max(P.mpMax,100);startDK();P.dkFlt=null;E.length=0;DMG={};k0=G.kills;
 const T={prairie:['goblin','orc','bandit','kobold'],grave:['ghoul','archer','bshield','robber'],ice:['fsoldier','orcar','fassn','fsoldier']}[m];let hpA=0,hpN=0,bs=null,bd=0;
 if(boss){bs=spawnE('kking',P.x+40,P.y);bs.spawnT=0;bs.max=bs.hp=BH;G.boss=bs}
 const S=30*60;for(let i=0;i<S;i++){P.dkT=20;P.roAdd=0;P.mp=P.mpMax;P.bcdm=P.bcdm;if(!boss)while(E.filter(e=>!e.dead).length<14){const a=Math.random()*6.28,e=spawnE(T[Math.random()*4|0],P.x+Math.cos(a)*80,P.y+Math.sin(a)*95);if(!e)break;e.spawnT=0;e.trt=null;hpA+=e.max;hpN++;e._c=1;e.og=0}
  if(!nx){P.dpC=null;P.roC=null;P.flC=null;P.lsC=null;P.jmpW=0}
  if(nx&&P.dkT>0&&!P.jmp){const z=fogLive&&fogLive();if(z&&z.t>4)fogNext()}
  HPV=null;const L=E.filter(e=>e._c&&!e.dead);P.lvQ=0;PBOT(i+9);const k=L.filter(e=>e.dead).length;KK+=k;if(bs){bdm+=Math.max(0,BH-bs.hp);bs.hp=BH;bs.dead=false;bs.x=P.x+(bs.x>P.x?1:-1)*Math.min(60,Math.abs(bs.x-P.x))}P.hp=P.maxhp;if(P.dead||G.over)return 'DEAD'}
 return {k:G.kills-k0,hp:hpN?Math.round(hpA/hpN):0,B:Math.round(skBase()),bdps:bs?Math.round(bdm/60):0,D:Object.entries(DMG||{}).sort((a,b)=>b[1]-a[1]).slice(0,7).map(([k,v])=>k+Math.round(v/60)).join(' ')}}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for k,v,f in (('파괴',B['파괴'],'f'),('지배',B['지배'],'c'),('저주',B['저주'],'x')):
            for m,bs in (('prairie',0),('prairie',15000)):
                for nx in (1,):
                    R=[]
                    for _ in range(4):R.append(await pg.evaluate(JS,[m,v,f,nx,bs]))
                    if any(isinstance(r,str) for r in R):print(k,m,R);continue
                    print(sorted(r['bdps' if bs else 'k'] for r in R),k,'BOSS' if bs else m,'2타O' if nx else '2타X','kill/min',round(sum(r['k'] for r in R)/4),'bossdps',round(sum(r['bdps'] for r in R)/4),'hp',R[0]['hp'],'B',R[0]['B'],R[0]['D'],flush=True)
        print(pg.er[:3])
asyncio.run(main())
