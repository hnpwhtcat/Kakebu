from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{PGO('grave',{flame:4});G.test=false;G.mrt=412.5;G.mk=873;G.mt=380;G.riftDone=true;G.pikaSeen=1;G.roboDone=1;window.canSave=()=>true;saveRun();const R=JSON.parse(localStorage.getItem(RKEY));
 const old=JSON.parse(JSON.stringify(R));delete old.cur.rt;delete old.cur.mk;
 loadRun();const a={mrt:G.mrt,mk:G.mk,mt:G.mt,rift:G.riftDone,pika:G.pikaSeen,robo:G.roboDone,map:G.map};
 localStorage.setItem(RKEY,JSON.stringify(old));loadRun();const b={mrt:G.mrt,mk:G.mk,mt:G.mt};
 for(let i=0;i<60;i++)update(1/30);return JSON.stringify({savedCur:R.cur.rt+'/'+R.cur.mk,newSave:a,oldSave:b,after2s:G.mrt.toFixed(1)})}"""))
        print('ERR',pg.er[:3])
asyncio.run(main())
