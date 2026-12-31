from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for comp in (['leon','elis','exo','balt'],['leon','exo','kail','balt'],None):
          for m in ('prairie','ice'):
            r=await pg.evaluate("""([m,B,C])=>{PGO(m,B);SAVE.hpM=3;window.HPKF=C;G.hpDone=0;HPV=null;startDK();P.dkT=40;G.rl={p:[],sk:[],ev:[],use:{},s0:{}};hpStart(false);let i=0,pot=0;for(;i<30*200;i++){PBOT(i);if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}if(P.dead||G.over)break;if(HPV&&HPV.rw)break;if(!HPV)break}
             return JSON.stringify({rec:G.rl.hp,ev:(G.rl.ev||[]).map(x=>x[1]).join(' / ').slice(0,600),pot,dk:P.dkT|0})}""",[m,B['파괴'],comp])
            print(comp,m,r,flush=True)
        print('ERR',pg.er[:4])
asyncio.run(main())
