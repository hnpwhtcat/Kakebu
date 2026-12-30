from ptestN import *
JS=r"""([id,dk])=>{const map='prairie';PGO(map,{});P.subs={[id]:3};G.hpDone=true;recalc();P.mpMax=200;P.mp=200;E.length=0;for(const k in PKS)delete PKS[k];if(dk){startDK();P.dkFlt=null;P.dkFx=null}
const step=()=>{P.dkT=dk?30:0;P.hp=P.maxhp;P.mp=P.mpMax;G.paused=false;G.lvQ=G.lvS=0;P.atkCd=9;P.atkT=9;P.inv=9;for(const e of E)if(!e._t)e.dead=true;const hs0=G.hs;update(1/30)};
for(let i=0;i<45;i++)step();E.length=0;const L=[];for(let i=0;i<6;i++){const a=(i-2.5)*.35,e=spawnE('orc',P.x+Math.cos(a)*34,P.y+Math.sin(a)*34);e.spawnT=0;e._t=1;e.hp=e.max=9e6;e.sp=0;L.push(e)}P.f=1;for(let i=0;i<6;i++)step();
const oh=hitE,oa=addShake,os=sfx,on=snd;let T=0,hit=[],shk=0,snds=[],hs=0,ph=0;window.hitE=function(e,d,...r){const h=e.hp;const q=oh(e,d,...r);if(h-e.hp>0&&SRC!=='atk')hit.push([T,h-e.hp]);return q};window.addShake=function(a,t){shk=Math.max(shk,a);return oa(a,t)};window.sfx=function(k){snds.push(k);return os(k)};window.snd=function(k,...r){snds.push(k);return on(k,...r)};
const phase=(press,n)=>{HSL=-99;hit=[];shk=0;snds=[];hs=0;let kk=0;const x0=L.map(e=>[e.x,e.y]);let mv=0;T=0;press();for(let i=0;i<n;i++){T=i/30;const b=G.hs||0;step();hs=Math.max(hs,G.hs||0,b);kk=Math.max(kk,Math.hypot(G.kkx||0,G.kky||0));L.forEach((e,j)=>{mv=Math.max(mv,Math.hypot(e.x-x0[j][0],e.y-x0[j][1]))})}
 const tot=hit.reduce((a,h)=>a+h[1],0),ts=[...new Set(hit.map(h=>h[0].toFixed(2)))];return {first:hit[0]?+hit[0][0].toFixed(2):null,last:hit.length?+hit[hit.length-1][0].toFixed(2):null,times:ts.length,hs:+hs.toFixed(3),shake:shk,cam:+kk.toFixed(1),move:Math.round(mv),B:Math.round(tot/skBase()/6*100),snd:[...new Set(snds)].join('+')}};
let r1,r2=null;try{r1=phase(()=>useBtn(id,0,0),dk?(id==='roar'||id==='maw'||id==='landslide'?45:16):50)}catch(e){r1='ERR '+e.message}
if(dk){const N={dpull:()=>P.dpC&&dpNext(),flame:()=>P.flC&&flNext(),lunge:()=>P.jmpW>G.t&&jumpSlam()}[id];if(N){for(let i=0;i<8;i++)step();if(id==='dfog'||id==='maw')for(const e of L){e.cx=2;e.cxT=G.t+9}let ok=0;r2=phase(()=>{ok=!!({dpull:P.dpC,roar:P.roC,flame:P.flC,landslide:P.lsC,lunge:P.jmpW>G.t,dfog:fogLive(),maw:P.mwC}[id]);N()},55);r2.ok=ok}}
window.hitE=oh;window.addShake=oa;window.sfx=os;window.snd=on;return {r1,r2}}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for id in ('lunge','flame','roar','dpull','maw','dfog','landslide','cspear','frost','bwall','rmark'):
            for dk in (0,1):
                r=await pg.evaluate(JS,[id,dk]);print(id,'DK' if dk else '--','1:',r['r1']);
                if r['r2']:print('        2:',r['r2'])
        print(pg.er[:2])
asyncio.run(main())
