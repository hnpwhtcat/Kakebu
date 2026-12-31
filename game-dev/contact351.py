from ptestN import *
import json,sys
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        r=await pg.evaluate("""()=>{const L=Object.values(ED).filter(d=>d.elite&&!d.boss&&!d.hero&&!d.duel&&!d.stat&&ANIM[d.anim]).map(d=>d.id).concat(['cguard','orc','bshield','fmage']);const out={};
 for(const t of L){PGO('ice',{});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];WARN=[];HZ=[];P.maxhp=P.hp=1e7;P.def=0;const e=spawnE(t,P.x+12,P.y);e.spawnT=0;if(!ED[t].elite){e.elite=1}e.hvCd=999;let tot=0,ct=0;const h0=window.hurtP;
  window.hurtP=function(dm,f,src){const b=P.hp;h0.apply(this,arguments);const l=b-P.hp;if(l>0){tot+=l;if(new Error().stack.includes('updEnemies'))ct+=l}};
  try{for(let i=0;i<150;i++){P.swing=99;P.s1t=0;G.paused=false;G.lvQ=G.lvS=0;if(e.dead)break;update(1/30);for(const o of E)if(o!==e&&!o.d.boss)o.dead=true}}catch(x){out[t]='ERR '+x}window.hurtP=h0;
  out[t]=[ED[t].name,Math.round(tot),Math.round(ct),!!ED[t].hvw]}
 return JSON.stringify(out)}""")
        json.dump(json.loads(r),open(sys.argv[1],'w'),ensure_ascii=False);print('ERR',pg.er[:3])
asyncio.run(main())
