import sys,json,asyncio
from m352 import boot2,async_playwright
import m352
m352.PORT=sys.argv[1]
JS=r"""(c)=>{PGO('prairie',{roar:4,dpull:4,cspear:4,grasp:4,bwall:3});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];for(const k in PKS)delete PKS[k];state='play';G.paused=false;P.maxhp=P.hp=1e6;P.mpMax=P.mp=999;P.s7cd=0;P.gcd=0;P.mgT=0;BW.length=0;P.chg=null;window.GSW=null;
 const g=$('skG'),r=g.getBoundingClientRect(),X=r.left+r.width/2,Y=r.top+r.height/2;
 const ev=(el,t,x,y,id)=>el.dispatchEvent(new PointerEvent(t,{bubbles:true,cancelable:true,clientX:x,clientY:y,pointerId:id||1,pointerType:'touch',isPrimary:(id||1)===1}));
 const up=(n)=>{for(let i=0;i<n;i++){G.paused=false;update(1/30)}};
 if(c==='surr'){for(let i=0;i<8;i++){const a=i/8*6.283,m=spawnE('goblin',P.x+Math.cos(a)*14,P.y+Math.sin(a)*12);m.spawnT=0;m.hp=m.max=1e6}up(10)}
 if(c==='stun')P.stunT=1.5;if(c==='frz')P.frzT=1.5;
 if(c==='joy')ev(cv,'pointerdown',100,600,2);
 const mg0=P.mgT;let roarMp=null;
 if(c==='charge'){const b=$('sk3');const rb=b.getBoundingClientRect();ev(b,'pointerdown',rb.left+5,rb.top+5,3);up(5);roarMp=P.mp}
 if(c==='cdsoon')P.s7cd=.3;
 const fl=(moves,end)=>{ev(g,'pointerdown',X,Y);for(const d of moves)ev(g,'pointermove',X+d,Y);if(end==='cancel')ev(g,'pointercancel',X+30,Y);else ev(g,'pointerup',X+end,Y)};
 if(c==='f0')fl([],30);else if(c==='f1')fl([30],30);else if(c==='f2')fl([8,30],30);else if(c==='tap')fl([3],4);else if(c==='tap5')fl([2,5],5);else if(c==='cancel')fl([30],'cancel');
 else fl([6,14,24],24);
 let roarAfter=null;if(c==='charge'){const b=$('sk3');const mp1=P.mp;ev(b,'pointerup',0,0,3);roarAfter={mpSpent:Math.round(mp1-P.mp),chg:P.chg?P.chg.id:null}}
 up(c==='cdsoon'?20:3);if(c==='joy')ev(cv,'pointerup',100,600,2);
 let inside=0;if(c==='surr'){for(const e of E)if(!e.dead&&Math.hypot(e.x-P.x,e.y-P.y)<30)inside++}
 const wall=BW.length>0,mg=P.mgT>0&&!(mg0>0);
 return JSON.stringify({c,wall,mortgage:mg,chg:P.chg?P.chg.id:null,roarAfter,inside:c==='surr'?inside:undefined,rec:[G.bwN,G.bwB,G.bwTapMove,G.bwPush,G.bwCx]})}"""
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        for c in ['f0','f1','f2','tap','tap5','charge','cdsoon','cancel','surr','stun','frz','joy']:
            print(await pg.evaluate(JS,c),flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main())
