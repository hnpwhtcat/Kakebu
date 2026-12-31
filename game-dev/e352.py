import sys,json
from m352 import *
EL="""([t,mode,secs])=>{window.__s=777;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};PGO('prairie',{},1);P.subs={};G.mt=G.t=G.pt=100;recalc();P.hp=P.maxhp;P.pot=0;G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];WARN=[];HZ=[];BEAMS.length=0;
 G.noTr=1;const e=spawnE(t,P.x+14,P.y);G.noTr=0;e.spawnT=0;if(!ED[t].elite)e.elite=1;e.trt=null;let tot=0,nw=0,hv=0;const sw=new Set();const mh=P.maxhp;const sp=P.spd;let maxHit=0;
 for(let i=0;i<secs*30;i++){P.swing=99;P.s1t=0;G.paused=false;G.lvQ=G.lvS=0;P.hp=1e7;P.maxhp=1e7;
  for(const w of WARN)if(!sw.has(w)){sw.add(w);nw++}
  if(mode==='dodge'){const dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy)||1;let danger=WARN.length>0||(e.wu>0)||(e.act&&!e.hitDone)||HZ.some(h=>Math.hypot(h.x-P.x,h.y-P.y)<(h.r||30)+10);let vx=0,vy=0;
   if(danger){vx=dx/d;vy=dy/d;for(const w of WARN){if(w.k==='l'){const px=-Math.sin(w.a),py=Math.cos(w.a),s=(P.x-w.x)*px+(P.y-w.y)*py>=0?1:-1;vx=px*s;vy=py*s}}}
   else if(d>eR(e)+14){vx=-dx/d;vy=-dy/d}
   P.x+=vx*sp/30;P.y+=vy*sp/30;P.moving=!!(vx||vy)}
  const h=P.hp;update(1/30);const l=h-P.hp;if(l>0){tot+=l;maxHit=Math.max(maxHit,l)}e.hp=e.max;for(const o of E)if(o!==e&&!o.d.boss)o.dead=true}
 P.maxhp=mh;return [Math.round(tot),nw,Math.round(maxHit),Math.round(e.dmg),Math.round(mh)]}"""
async def m():
    async with async_playwright() as p:
        pg=await boot2(p)
        L=await pg.evaluate("()=>Object.values(ED).filter(d=>d.elite&&!d.boss&&!d.hero&&!d.duel&&!d.stat&&!d.herald&&ANIM[d.anim]).map(d=>d.id).concat(['cguard','orc','bshield'])")
        out={}
        for t in L:
            a=await pg.evaluate(EL,[t,'stand',5]);b=await pg.evaluate(EL,[t,'dodge',10])
            nm=await pg.evaluate(f"()=>ED['{t}'].name+(ED['{t}'].hvw?' (hvw)':'')+' '+(ED['{t}'].beh||ED['{t}'].ai||'')")
            out[t]=[nm,a,b];print(t,nm,'stand5',a,'dodge10',b,flush=True)
        json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
        print('ERR',pg.er[:3])
asyncio.run(m())
