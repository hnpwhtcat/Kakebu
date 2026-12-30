from ptestN import *
JS="""([m,t,mt,avoid,dk])=>{PGO(m,{dpull:4,lunge:3,thunder:2,maw:2,aspd2:4,atkp:3,armr:3,hpp:3,bwall:2,landslide:2});P.main='c';G.mt=mt;P.lv=22;G.hpDone=true;recalc();E.length=0;for(const k in PKS)delete PKS[k];const b=spawnE(t,P.x+60,P.y);b.spawnT=0;G.boss=b;b.hp=b.max=1e7;if(dk){startDK();P.dkFlt=null}const H=180;const S={};let tot=0,n=0,big=0;const N=30*60,oh=hurtP;let act='';
window.hurtP=function(d,f,q){const h=P.hp,r=oh(d,f,q);const v=h-P.hp;if(v>0){tot+=v;n++;big=Math.max(big,v);const k=(q&&(q.act||q.st)||'기타')+'';S[k]=(S[k]||0)+1}return r};
let w5=0;const Q=[];for(let i=0;i<N;i++){P.dkT=dk?20:0;P.maxhp=H;P.hp=H;P.lsT=0;for(const e of E)if(e!==b&&!e.dead&&!e.illu)e.dead=true;G.paused=false;G.lvQ=G.lvS=0;const dx=b.x-P.x,dy=b.y-P.y,d=Math.hypot(dx,dy)||1;let vx=0,vy=0;if(avoid&&(b.st==='tele'&&b.stt<.35||b.st==='charge')){vx=-Math.sin(b.ba);vy=Math.cos(b.ba)}else if(d>24){vx=dx/d;vy=dy/d}
 if(avoid){const L=[...WARN.filter(w=>w.r).map(w=>[w.x,w.y,w.r]),...HZ.filter(h=>h.r&&['warn','irain','shell','bolt'].includes(h.k)).map(h=>[h.x,h.y+8,h.r])];let gx=0,gy=0;for(const [x,y,r] of L){const ox=P.x-x,oy=(P.y+8-y)/.6,q=Math.hypot(ox,oy)||1;if(q<r*1.15+8){gx+=ox/q*(1.2-q/(r*1.15+8));gy+=oy/q*(1.2-q/(r*1.15+8))}}const g=Math.hypot(gx,gy);if(g>.02){vx=gx/g;vy=gy/g}else if(L.length&&d<60){vx=vy=0}}
 P.x+=vx*P.spd/30;P.y+=vy*P.spd/30;P.moving=!!(vx||vy);P.f=dx<0?-1:1;const t0=tot;update(1/30);Q.push(tot-t0);if(Q.length>150)Q.shift();w5=Math.max(w5,Q.reduce((a,v)=>a+v,0));b.hp=Math.max(b.hp,5e6)}window.hurtP=oh;return {n,dps:+(tot/60).toFixed(1),big:Math.round(big),w5:Math.round(w5),pct:Math.round(big/H*100),S:Object.entries(S).map(([k,v])=>k+v).join(' ')}}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for m,t,mt in (('prairie','bargul',300),('grave','gkeeper',300),('ice','fhero',300),('prairie','baal',600),('grave','fking',600),('ice','lich',600)):
            a=await pg.evaluate(JS,[m,t,mt,0,1]);b=await pg.evaluate(JS,[m,t,mt,1,1]);print(t,'붙어있기',a,'\n        피하기',b,flush=True)
        print(pg.er[:2])
asyncio.run(main())
