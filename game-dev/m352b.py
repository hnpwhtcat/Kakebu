import sys,json
from m352 import *
SIM2="""([map,stand,seed])=>{window.__s=seed;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};PGO(map,{},8);G.t=90;G.pt=100;G.hpAt=9999;G.hpDone=1;recalc();P.hp=P.maxhp;const RN=new Set(['해골 궁수','망령 궁수','타락한 석궁병','청염 사제','서리 마법사','얼어붙은 오크 궁수','균열 사수','얼음 해골 마법사']);for(const d of Object.values(ED))if(d.minion&&['arrow3','pierce','buff','frost','spit','dirt'].includes(d.ms))RN.add(d.name);let pot=0,rg=0;
 for(let i=0;i<30*180;i++){const x=P.x,y=P.y;PBOT(i);if(stand){P.x=x;P.y=y}if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}if(P.dead||G.over)break}
 for(const [k,v] of Object.entries(TKL))if(RN.has(k))rg+=v;return [Math.round(TKL.tk||0),Math.round(rg)]}"""
async def main2():
    async with async_playwright() as p:
        pg=await boot2(p);res={}
        for m in ('prairie','grave','ice'):
            for st in (1,0):
                v=[await pg.evaluate(SIM2,[m,st,sd]) for sd in (11,222,3333)]
                print(m,'stand' if st else 'move',v,flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main2())
